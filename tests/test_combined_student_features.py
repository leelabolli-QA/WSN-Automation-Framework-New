import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import run_tests


class CombinedStudentFeatureTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.project_root = Path(self.temp_dir.name)
        self.features_dir = self.project_root / "features"
        self.features_dir.mkdir()
        (self.features_dir / "student_HPS.feature").write_text("Feature: HPS\n")
        (self.features_dir / "student_CA.feature").write_text("Feature: CA\n")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_resolves_selected_student_feature_names_and_paths(self):
        selected = run_tests.resolve_student_features(
            self.project_root,
            ["student_HPS.feature", "features/student_CA.feature", "student_HPS.feature"],
        )

        self.assertEqual(
            selected,
            [
                str((self.features_dir / "student_HPS.feature").resolve()),
                str((self.features_dir / "student_CA.feature").resolve()),
            ],
        )

    def test_feature_selection_only_overrides_student(self):
        selected = [
            str((self.features_dir / "student_HPS.feature").resolve()),
            str((self.features_dir / "student_CA.feature").resolve()),
        ]

        self.assertEqual(
            run_tests.feature_paths_for("dev", "student", selected), selected
        )
        self.assertEqual(
            run_tests.feature_paths_for("dev", "faculty", selected),
            ["features/faculty_all.feature"],
        )

    def test_rejects_missing_or_outside_student_features(self):
        with self.assertRaises(FileNotFoundError):
            run_tests.resolve_student_features(
                self.project_root, ["student_missing.feature"]
            )
        with self.assertRaises(ValueError):
            run_tests.resolve_student_features(
                self.project_root, [str(self.project_root.parent / "outside.feature")]
            )

    def test_behave_run_receives_each_selected_feature(self):
        feature_paths = [
            str(self.features_dir / "student_HPS.feature"),
            str(self.features_dir / "student_CA.feature"),
        ]
        completed = type("Completed", (), {"returncode": 0})()
        with patch.object(run_tests.subprocess, "run", return_value=completed) as run:
            result = run_tests._run_behave_once(
                feature_paths, "student", "dev", self.project_root / "results"
            )

        self.assertEqual(result, 0)
        command = run.call_args.args[0]
        self.assertEqual(command[3:5], feature_paths)

    def test_each_selected_student_feature_is_its_own_run(self):
        selected = [
            str((self.features_dir / "student_HPS.feature").resolve()),
            str((self.features_dir / "student_CA.feature").resolve()),
        ]
        self.assertEqual(
            run_tests.feature_runs_for("dev", "student", selected),
            [[selected[0]], [selected[1]]],
        )
        self.assertEqual(
            run_tests.feature_runs_for("dev", "faculty", selected),
            [["features/faculty_all.feature"]],
        )
        self.assertEqual(
            run_tests.feature_runs_for("dev", "student"),
            [["features/student.feature"]],
        )

    def test_matrix_runs_behave_once_per_selected_student_feature(self):
        calls = []

        def fake_run_once(feature_paths, persona, env_name, results_dir, *args):
            calls.append((list(feature_paths), persona, Path(results_dir).name))
            return 0

        with patch.object(run_tests, "__file__", str(self.project_root / "run_tests.py")), \
                patch.object(run_tests, "_ensure_dotenv_loaded"), \
                patch.object(run_tests, "has_credentials", return_value=True), \
                patch.object(run_tests, "_run_behave_once", side_effect=fake_run_once), \
                patch.object(run_tests, "find_allure_executable", side_effect=FileNotFoundError), \
                patch.object(run_tests, "create_chart"), \
                patch.object(run_tests.webbrowser, "open", return_value=True):
            result = run_tests.run_full_matrix(
                personas=["faculty", "student"], envs=["dev"],
                student_features=["student_HPS.feature", "student_CA.feature"],
            )

        self.assertEqual(result, 0)
        self.assertEqual(
            [(len(paths), persona, name) for paths, persona, name in calls],
            [
                (1, "faculty", "allure-results-dev-faculty"),
                (1, "student", "allure-results-dev-student-student_HPS"),
                (1, "student", "allure-results-dev-student-student_CA"),
            ],
        )


if __name__ == "__main__":
    unittest.main()
