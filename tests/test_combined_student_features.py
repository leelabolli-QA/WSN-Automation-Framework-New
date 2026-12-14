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


if __name__ == "__main__":
    unittest.main()
