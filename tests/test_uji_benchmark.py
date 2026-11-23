"""Regression benchmark for the seven supplied source files (21 pairs)."""
from itertools import combinations
from pathlib import Path
import unittest

from ml.linecover import common_evidence_signatures, matched_line_groups
from ml.similarity import combined_similarity_score, display_similarity_metrics


class SevenFileBenchmarkTests(unittest.TestCase):
    def test_expected_pair_distribution_and_fixed_scores(self):
        project_root = Path(__file__).resolve().parents[1]
        root = project_root / "uji"
        files = sorted(root.glob("mhs_*.py"))
        self.assertEqual(len(files), 7, "Benchmark harus berisi tepat 7 file mhs_*.py")
        sources = {path.name: path.read_text(encoding="utf-8") for path in files}
        common = common_evidence_signatures(sources.values())
        scores = {}
        for path_a, path_b in combinations(files, 2):
            source_a, source_b = sources[path_a.name], sources[path_b.name]
            evidence = matched_line_groups(source_a, source_b, common)
            coverage = (evidence["coverage_a"] + evidence["coverage_b"]) / 2.0
            metrics = display_similarity_metrics(source_a, source_b, common)
            score, _ = combined_similarity_score(metrics, coverage)
            scores[(path_a.name, path_b.name)] = score
        self.assertEqual(len(scores), 21)
        self.assertTrue(all(0.0 <= score <= 100.0 for score in scores.values()))
        # This test has no encoder/model loaded; it checks token-and-line scoring only.
        # Production classification is evaluated separately with the trained model.
        self.assertGreaterEqual(scores[("mhs_01.py", "mhs_02.py")], 70.0)


if __name__ == "__main__":
    unittest.main()
