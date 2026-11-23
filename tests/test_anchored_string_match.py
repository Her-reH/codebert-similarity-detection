import unittest
from pathlib import Path

from ml.linecover import matched_line_groups

ROOT = Path(__file__).resolve().parents[1]


def _marked(groups, side):
    return set(groups[f"exact_{side}"]) | set(groups[f"distinctive_{side}"]) | set(groups[f"approximate_{side}"])


class AnchoredStringMatchTests(unittest.TestCase):
    def test_string_only_changes_are_matched_between_anchors(self):
        a = (ROOT / "uji" / "mhs_01.py").read_text(encoding="utf-8")
        b = (ROOT / "uji" / "mhs_02.py").read_text(encoding="utf-8")
        groups = matched_line_groups(a, b)
        self.assertEqual(groups["coverage_a"], 100.0)
        marked = _marked(groups, "a")
        for line in (21, 27, 48, 68, 78):  # for col in [...], print, numeric_cols, y = df[...], print
            self.assertIn(line, marked)

    def test_unanchored_prints_are_not_paired(self):
        a = 'print("halo dunia")\n'
        b = 'print("selamat pagi")\n'
        groups = matched_line_groups(a, b)
        self.assertEqual(_marked(groups, "a"), set())

    def test_numbers_must_still_match(self):
        a = "x = load()\ny = x * 0.25\nz = model(x, y)\nprint(z)\n"
        b = "x = load()\ny = x * 0.75\nz = model(x, y)\nprint(z)\n"
        groups = matched_line_groups(a, b)
        self.assertNotIn(2, _marked(groups, "a"))


class SimilarityScoreTests(unittest.TestCase):
    def test_score_equals_mean_line_coverage(self):
        from ml.similarity import combined_similarity_score

        score, parts = combined_similarity_score((0.71, 0.83, 0.96), 90.0, 0.99)
        self.assertAlmostEqual(score, 90.0)

    def test_independent_lines_are_not_anchored_across_long_gaps(self):
        a = "x = 1\n" + "".join(f'print("a{i}")\n' for i in range(6)) + "y = 2\n"
        b = "x = 1\n" + "".join(f'print("b{i}")\n' for i in range(6)) + "y = 2\n"
        groups = matched_line_groups(a, b)
        self.assertFalse(set(range(2, 8)) & _marked(groups, "a"))


if __name__ == "__main__":
    unittest.main()
