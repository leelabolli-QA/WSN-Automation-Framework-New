import os
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from scripts import run_persona_reports as runner


class PersonaReportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.script = self.root / "scripts" / "run_persona_reports.py"
        self.script.parent.mkdir()
        self.results = self.root / "reports" / "allure-results-faculty"
        self.results.mkdir(parents=True)
        self.old_result = self.results / "old-result.json"
        self.old_result.write_text("{}", encoding="utf-8")
        self.dashboard = self.root / "reports" / "html-report" / "faculty-executive-dashboard.html"
        self.dashboard.parent.mkdir(parents=True)
        self.dashboard.write_text("previous report", encoding="utf-8")

    def test_missing_allure_preserves_previous_results(self):
        with patch.object(runner, "__file__", str(self.script)), \
                patch.object(runner, "find_allure_executable", return_value=None):
            self.assertEqual(runner.run_persona("faculty"), 1)
        self.assertTrue(self.old_result.exists())
        self.assertEqual(self.dashboard.read_text(encoding="utf-8"), "previous report")

    def test_no_scenarios_preserves_dashboard_and_returns_failure(self):
        with patch.object(runner, "__file__", str(self.script)), \
                patch.object(runner, "find_allure_executable", return_value="allure"), \
                patch.object(runner, "report_environment", return_value={"ENV": "dev"}), \
                patch.object(runner.subprocess, "run", return_value=SimpleNamespace(returncode=0)) as run:
            self.assertEqual(runner.run_persona("faculty"), 1)
        self.assertEqual(run.call_count, 2)
        self.assertEqual(self.dashboard.read_text(encoding="utf-8"), "previous report")

    def test_failed_scenarios_still_generate_reports_with_selected_environment(self):
        def fake_run(command, **kwargs):
            if command[1:3] == ["-m", "behave"]:
                (self.results / "new-result.json").write_text("{}", encoding="utf-8")
                return SimpleNamespace(returncode=1)
            return SimpleNamespace(returncode=0)

        with patch.object(runner, "__file__", str(self.script)), \
                patch.object(runner, "find_allure_executable", return_value="allure"), \
                patch.object(runner, "report_environment", return_value={"ENV": "prod"}), \
                patch.object(runner.subprocess, "run", side_effect=fake_run) as run, \
                patch.object(runner, "push_to_reports_repo", return_value=None):
            self.assertEqual(runner.run_persona("faculty"), 1)
        dashboard_call = run.call_args_list[2]
        self.assertEqual(dashboard_call.args[0][1:3], ["-m", "utils.executive_report"])
        self.assertEqual(dashboard_call.kwargs["env"]["ENV"], "prod")
        self.assertEqual(dashboard_call.kwargs["env"]["PERSONA"], "faculty")
        self.assertIn("Environment=prod", (self.results / "environment.properties").read_text(encoding="utf-8"))
        self.assertFalse(self.old_result.exists())

    def test_run_key_keeps_features_separate(self):
        self.assertEqual(runner.make_run_key("student"), "student")
        self.assertEqual(runner.make_run_key("student", "x/student_HPS.feature"), "student-student_HPS")
        self.assertEqual(
            runner.make_run_key("student", "x/student_CA.feature", "Open card"),
            "student-student_CA-Open_card",
        )
        self.assertEqual(
            runner.make_run_key("student", "student_B2C&Try_selfserve.feature"),
            "student-student_B2C_Try_selfserve",
        )

    def test_bundled_java_is_used_when_no_java_on_path(self):
        java = self.root / "report-tools" / "java"
        java_bin = java / "bin" / ("java.exe" if os.name == "nt" else "java")
        java_bin.parent.mkdir(parents=True)
        java_bin.touch()
        with patch.object(runner.sys, "prefix", str(self.root)), \
                patch.dict(os.environ, {}, clear=True), \
                patch.object(runner.shutil, "which", return_value=None):
            self.assertEqual(runner.report_environment()["JAVA_HOME"], str(java))


if __name__ == "__main__":
    unittest.main()
