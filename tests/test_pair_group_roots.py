import unittest

import pandas as pd

from ml.pair_groups import _pair_group_roots


class PairGroupRootTests(unittest.TestCase):
    def test_known_groups_are_namespaced_by_parent_directory(self):
        pairs = pd.DataFrame(
            [
                {
                    "File_1": "course_a/source/files/a.py",
                    "File_2": "course_a/source/files/b.py",
                    "Group": "assignment_1",
                },
                {
                    "File_1": "course_b/source/files/c.py",
                    "File_2": "course_b/source/files/d.py",
                    "Group": "assignment_1",
                },
            ]
        )

        roots = _pair_group_roots(pairs)

        self.assertEqual(
            roots["course_a/source/files/a.py"],
            roots["course_a/source/files/b.py"],
        )
        self.assertEqual(
            roots["course_b/source/files/c.py"],
            roots["course_b/source/files/d.py"],
        )
        self.assertNotEqual(
            roots["course_a/source/files/a.py"],
            roots["course_b/source/files/c.py"],
        )

    def test_missing_groups_from_same_source_share_one_holdout_group(self):
        pairs = pd.DataFrame(
            [
                {
                    "File_1": "course/kaggle/files/submission1.py",
                    "File_2": "course/kaggle/files/submission2.py",
                    "Group": None,
                },
                {
                    "File_1": "course/kaggle/files/submission3.py",
                    "File_2": "course/kaggle/files/submission4.py",
                    "Group": None,
                },
            ]
        )

        roots = _pair_group_roots(pairs)
        expected = "course/kaggle/files::__unassigned_source__"

        for name in set(pairs["File_1"]) | set(pairs["File_2"]):
            self.assertEqual(roots[name], expected)

    def test_missing_groups_from_different_sources_remain_separate(self):
        pairs = pd.DataFrame(
            [
                {
                    "File_1": "course/kaggle/files/a.py",
                    "File_2": "course/kaggle/files/b.py",
                    "Group": None,
                },
                {
                    "File_1": "course/huggingface/files/c.py",
                    "File_2": "course/huggingface/files/d.py",
                    "Group": None,
                },
            ]
        )

        roots = _pair_group_roots(pairs)
        self.assertEqual(
            roots["course/kaggle/files/a.py"],
            roots["course/kaggle/files/b.py"],
        )
        self.assertEqual(
            roots["course/huggingface/files/c.py"],
            roots["course/huggingface/files/d.py"],
        )
        self.assertNotEqual(
            roots["course/kaggle/files/a.py"],
            roots["course/huggingface/files/c.py"],
        )

    def test_file_with_conflicting_known_groups_is_rejected(self):
        pairs = pd.DataFrame(
            [
                {
                    "File_1": "course/source/files/a.py",
                    "File_2": "course/source/files/b.py",
                    "Group": "assignment_1",
                },
                {
                    "File_1": "course/source/files/a.py",
                    "File_2": "course/source/files/c.py",
                    "Group": "assignment_2",
                },
            ]
        )

        with self.assertRaises(ValueError):
            _pair_group_roots(pairs)


    def test_windows_path_separators_are_normalized_for_namespaces(self):
        pairs = pd.DataFrame(
            [
                {
                    "File_1": r"course\kaggle\files\a.py",
                    "File_2": r"course\kaggle\files\b.py",
                    "Group": None,
                },
                {
                    "File_1": r"course\huggingface\files\c.py",
                    "File_2": r"course\huggingface\files\d.py",
                    "Group": None,
                },
            ]
        )

        roots = _pair_group_roots(pairs)
        self.assertEqual(
            roots[r"course\kaggle\files\a.py"],
            "course/kaggle/files::__unassigned_source__",
        )
        self.assertEqual(
            roots[r"course\huggingface\files\c.py"],
            "course/huggingface/files::__unassigned_source__",
        )
        self.assertNotEqual(
            roots[r"course\kaggle\files\a.py"],
            roots[r"course\huggingface\files\c.py"],
        )

    def test_missing_group_column_uses_source_level_grouping(self):
        pairs = pd.DataFrame(
            [
                {
                    "File_1": "source/files/a.py",
                    "File_2": "source/files/b.py",
                },
                {
                    "File_1": "source/files/c.py",
                    "File_2": "source/files/d.py",
                },
            ]
        )

        roots = _pair_group_roots(pairs)
        self.assertEqual(len(set(roots.values())), 1)


if __name__ == "__main__":
    unittest.main()
