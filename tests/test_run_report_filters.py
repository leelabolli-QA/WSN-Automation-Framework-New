import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def powershell_quote(value):
    return "'" + str(value).replace("'", "''") + "'"


@unittest.skipUnless(os.name == "nt", "The report runner requires Windows PowerShell")
class RunReportFilterTests(unittest.TestCase):
    def test_feature_scenario_and_tag_combinations(self):
        cases = [
            (None, [], {"Select (one)", "Select (one) extra", "Other", "Outline -- @1.1 ", "Outline -- @1.2 "}),
            ("Select (one)", [], {"Select (one)"}),
            (None, ["@one,@two"], {"Select (one)", "Select (one) extra", "Other"}),
            (None, ["@one", "@shared"], {"Select (one)"}),
            ("Select (one)", ["@one", "@shared"], {"Select (one)"}),
            ("Select (one)", ["@two"], set()),
            ("Outline", [], {"Outline -- @1.1 ", "Outline -- @1.2 "}),
        ]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            script = (ROOT / "run-report.ps1").read_text(encoding="utf-8")
            original = '$python = Join-Path $root ".venv\\Scripts\\python.exe"'
            self.assertIn(original, script)
            script = script.replace(original, "$python = " + powershell_quote(sys.executable), 1)
            runner = root / "run-report.ps1"
            runner.write_text(script, encoding="utf-8")
            features = root / "features"
            (features / "steps").mkdir(parents=True)
            (features / "selection.feature").write_text(
                """Feature: Selection
  @one @shared
  Scenario: Select (one)
    Given a passing step
  @two
  Scenario: Select (one) extra
    Given a passing step
  @two @shared
  Scenario: Other
    Given a passing step
  Scenario Outline: Outline
    Given a passing step
    Examples:
      | value |
      | first |
      | second |
""",
                encoding="utf-8",
            )
            (features / "steps" / "steps.py").write_text(
                'from behave import given\n\n@given("a passing step")\ndef step(context):\n    pass\n',
                encoding="utf-8",
            )
            env = os.environ.copy()
            env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
            for scenario, tags, expected in cases:
                with self.subTest(scenario=scenario, tags=tags):
                    command = (
                        "& " + powershell_quote(runner)
                        + " -Persona selection -Feature "
                        + powershell_quote(features / "selection.feature")
                    )
                    if scenario:
                        command += " -Scenario " + powershell_quote(scenario)
                    if tags:
                        command += " -Tags " + ",".join(powershell_quote(tag) for tag in tags)
                    command += "; exit $LASTEXITCODE"
                    completed = subprocess.run(
                        ["powershell", "-NoProfile", "-NonInteractive", "-Command", command],
                        cwd=root,
                        env=env,
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
                    results = root / "reports" / "allure-results" / "selection"
                    executed = {
                        result["name"]: result["status"]
                        for path in results.glob("*-result.json")
                        for result in [json.loads(path.read_text(encoding="utf-8"))]
                        if result["status"] != "skipped"
                    }
                    self.assertEqual(executed, {name: "passed" for name in expected})
                    self.assertTrue((root / "reports" / "html-report" / "selection-report.html").is_file())
                    self.assertTrue(
                        (root / "reports" / "html-report" / "selection-executive-dashboard.html").is_file()
                    )


if __name__ == "__main__":
    unittest.main()
