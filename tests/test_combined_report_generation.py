import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import run_tests


class CombinedReportGenerationTests(unittest.TestCase):
    def test_create_chart_creates_missing_output_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            chart = Path(temp_dir) / "nested" / "results.png"

            run_tests.create_chart(1, 0, 0, chart_path=str(chart))

            self.assertTrue(chart.is_file())

    def test_dashboard_is_written_even_if_allure_and_chart_generation_fail(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_root = Path(temp_dir)
            with patch.object(run_tests, "__file__", str(project_root / "run_tests.py")), \
                    patch.object(run_tests, "_ensure_dotenv_loaded"), \
                    patch.object(run_tests, "has_credentials", return_value=False), \
                    patch.object(run_tests, "find_allure_executable", return_value="allure"), \
                    patch.object(
                        run_tests.subprocess,
                        "run",
                        side_effect=FileNotFoundError("Allure CLI unavailable"),
                    ), \
                    patch.object(
                        run_tests,
                        "create_chart",
                        side_effect=OSError("Chart output unavailable"),
                    ), \
                    patch.object(run_tests.webbrowser, "open", return_value=True):
                result = run_tests.run_full_matrix(
                    personas=["student"],
                    envs=["dev"],
                )

            dashboard = (
                project_root
                / "reports"
                / "allure-report-combined"
                / "executive-dashboard-combined.html"
            )
            self.assertEqual(result, 0)
            self.assertTrue(dashboard.is_file())
            self.assertIn("<html", dashboard.read_text(encoding="utf-8").lower())

    def test_persona_dashboard_is_written_when_allure_is_unavailable(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_root = Path(temp_dir)

            def fake_run(command, **kwargs):
                if command[1:3] == ["-m", "behave"]:
                    results_dir = Path(command[-1])
                    results_dir.mkdir(parents=True, exist_ok=True)
                    (results_dir / "scenario-result.json").write_text(
                        '{"name":"Login","status":"passed","labels":[],"steps":[]}',
                        encoding="utf-8",
                    )
                    return SimpleNamespace(returncode=0)
                raise FileNotFoundError("Allure CLI unavailable")

            with patch.object(run_tests, "__file__", str(project_root / "run_tests.py")), \
                    patch.object(run_tests, "find_allure_executable", return_value="allure"), \
                    patch.object(run_tests.subprocess, "run", side_effect=fake_run), \
                    patch.object(run_tests.webbrowser, "open", return_value=True):
                result = run_tests.run_tests(
                    feature_path="features/faculty_all.feature",
                    persona="faculty",
                )

            dashboard = (
                project_root
                / "reports"
                / "allure-report-faculty"
                / "executive-dashboard-faculty.html"
            )
            self.assertEqual(result, 0)
            self.assertTrue(dashboard.is_file())


if __name__ == "__main__":
    unittest.main()
