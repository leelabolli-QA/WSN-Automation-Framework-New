import json
import os
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import call, patch

from features.environment import _apply_feature_report_account
from features.steps.newuser_steps.newuser_steps import _record_report_account
from utils.executive_report import generate_executive_dashboard, mask_username


class ExecutiveReportCredentialTests(unittest.TestCase):
    def _write_result(self, directory, name, role, environment, account=None, feature=None):
        result = {
            "name": name,
            "status": "passed",
            "labels": [
                {"name": "persona_role", "value": role},
                {"name": "environment", "value": environment},
            ] + ([{"name": "feature", "value": feature}] if feature else []),
            "steps": [],
        }
        if account:
            result["labels"].append({"name": "test_account", "value": account})
        (directory / f"{name}-result.json").write_text(
            json.dumps(result), encoding="utf-8"
        )

    def test_combined_dashboard_uses_masked_accounts_for_each_environment(self):
        accounts = {
            ("student", "dev"): ("dev.student@example.test", "dev-password"),
            ("student", "prod"): ("prod.student@example.test", "prod-password"),
            ("faculty", "prod"): ("prod.faculty@example.test", "prod-password"),
        }
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            results = root / "results"
            results.mkdir()
            self._write_result(results, "student-dev", "Student", "dev")
            self._write_result(results, "student-prod", "Student", "prod")
            self._write_result(results, "faculty-prod", "Faculty", "prod")
            output = root / "reports" / "combined.html"

            with patch(
                "config.env_config.get_persona_credentials",
                side_effect=lambda persona, env: accounts[(persona, env)],
            ):
                generate_executive_dashboard(
                    results,
                    output,
                    persona="combined",
                    extra_meta={"env": "dev"},
                )

            report = output.read_text(encoding="utf-8")
            for username in (
                "dev.student@example.test",
                "prod.student@example.test",
                "prod.faculty@example.test",
            ):
                self.assertIn(mask_username(username), report)
                self.assertNotIn(username, report)
            self.assertIn("Development", report)
            self.assertIn("Production", report)

    def test_individual_dashboard_uses_the_selected_environment_account(self):
        username = "prod.faculty@example.test"
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            results = root / "results"
            results.mkdir()
            self._write_result(results, "faculty", "Faculty", "prod")
            output = root / "reports" / "faculty.html"

            with patch(
                "config.env_config.get_persona_credentials",
                return_value=(username, "prod-password"),
            ) as get_credentials:
                generate_executive_dashboard(
                    results,
                    output,
                    persona="faculty",
                    extra_meta={"env": "prod"},
                )

            get_credentials.assert_called_once_with("faculty", "prod")
            report = output.read_text(encoding="utf-8")
            self.assertIn(mask_username(username), report)
            self.assertNotIn(username, report)

    def test_dashboard_prefers_accounts_entered_during_student_feature_runs(self):
        manual_emails = (
            "first.student@example.test",
            "second.student@example.test",
        )
        masked_emails = tuple(mask_username(email) for email in manual_emails)
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            results = root / "results"
            results.mkdir()
            self._write_result(
                results, "student-ca", "Student", "dev", masked_emails[0]
            )
            self._write_result(
                results, "student-hps", "Student", "dev", masked_emails[1]
            )
            output = root / "reports" / "combined.html"

            with patch(
                "config.env_config.get_persona_credentials",
                return_value=("configured.student@example.test", "password"),
            ):
                generate_executive_dashboard(
                    results,
                    output,
                    persona="combined",
                    extra_meta={"env": "dev"},
                )

            report = output.read_text(encoding="utf-8")
            for masked_email in masked_emails:
                self.assertIn(masked_email, report)
            self.assertNotIn("configured.student@example.test", report)

    def test_credentials_table_lists_each_feature_separately(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            results = root / "results"
            results.mkdir()
            self._write_result(results, "persona-1", "Student", "dev",
                               feature="Student Persona")
            self._write_result(results, "persona-2", "Student", "dev",
                               feature="Student Persona")
            self._write_result(results, "plan", "Student", "dev",
                               mask_username("new.one@example.test"),
                               feature="AI Plan Builder validation")
            self._write_result(results, "hps", "Student", "dev",
                               mask_username("new.two@example.test"),
                               feature="HPS validation")
            output = root / "reports" / "combined.html"

            with patch(
                "config.env_config.get_persona_credentials",
                return_value=("configured.student@example.test", "password"),
            ):
                generate_executive_dashboard(
                    results, output, persona="combined", extra_meta={"env": "dev"},
                )

            report = output.read_text(encoding="utf-8")
            section = report.split("3 · Credentials Used", 1)[1].split("</table>", 1)[0]
            self.assertIn("<th>Feature</th>", section)
            self.assertEqual(section.count("<tr><td>Development</td>"), 3)
            for feature, account in (
                ("Student Persona", mask_username("configured.student@example.test")),
                ("AI Plan Builder validation", mask_username("new.one@example.test")),
                ("HPS validation", mask_username("new.two@example.test")),
            ):
                self.assertIn(f"<td>{feature}</td><td>{account}</td>", section)
            self.assertNotIn("configured.student@example.test", report)

    def test_matrix_credential_check_uses_student_test_username_fallback(self):
        import run_tests

        with patch.dict(
            os.environ,
            {"DEV_TEST_USERNAME": "dev.student@example.test"},
            clear=True,
        ):
            self.assertTrue(run_tests.has_credentials("dev", "student"))

    def test_manual_account_is_masked_and_reused_for_later_feature_scenarios(self):
        context = SimpleNamespace(
            feature=SimpleNamespace(filename="features/student_CA.feature"),
            config=SimpleNamespace(userdata={}),
        )
        email = "manual.student@example.test"
        masked_email = mask_username(email)

        with patch("allure.dynamic.label") as label:
            _record_report_account(context, email)
            _apply_feature_report_account(context)

        self.assertEqual(
            context.config.userdata["executive_report_test_accounts"][
                str((Path.cwd() / "features" / "student_CA.feature").resolve()).lower()
            ],
            masked_email,
        )
        self.assertEqual(
            label.call_args_list,
            [
                call("test_account", masked_email),
                call("test_account", masked_email),
            ],
        )


if __name__ == "__main__":
    unittest.main()


class DynamicLabelReachesResultTest(unittest.TestCase):
    """allure-behave ignores allure.dynamic.label; our plugin must add it."""

    def test_dynamic_label_is_written_to_the_running_test(self):
        import allure
        import allure_commons
        from allure_commons.model2 import TestResult
        from allure_commons.reporter import AllureReporter
        from utils.allure_labels import register_dynamic_labels

        class _FakeListener:
            def __init__(self):
                self.logger = AllureReporter()

        listener = _FakeListener()
        test = TestResult(uuid="t1")
        listener.logger.schedule_test("t1", test)
        allure_commons.plugin_manager.register(listener)
        try:
            register_dynamic_labels()
            allure.dynamic.label("test_account", "w***9@yopmail.com")
            allure.dynamic.label("test_account", "w***9@yopmail.com")
        finally:
            allure_commons.plugin_manager.unregister(listener)

        values = [l.value for l in test.labels if l.name == "test_account"]
        self.assertEqual(values, ["w***9@yopmail.com"])
