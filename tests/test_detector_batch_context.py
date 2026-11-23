
"""Regression tests for consistent corpus-aware batch and detail scoring."""
from __future__ import annotations

from itertools import combinations
import unittest

import numpy as np

from ml.detector import SimilarityDetector

from tests._fakes import FakeEncoder, FakeEstimator, fake_whitener

class DetectorBatchContextTests(unittest.TestCase):
    def make_detector(self):
        return SimilarityDetector.from_components(FakeEstimator(), fake_whitener(), FakeEncoder())

    def test_batch_context_is_reused_by_detail(self):
        sources = [
            (
                "a",
                "import pandas as pd\n"
                "def load_data():\n"
                "    return pd.DataFrame()\n"
                "value = 10\n",
            ),
            (
                "b",
                "import pandas as pd\n"
                "def load_data():\n"
                "    return pd.DataFrame()\n"
                "result = 20\n",
            ),
            (
                "c",
                "import pandas as pd\n"
                "def load_data():\n"
                "    return pd.DataFrame()\n"
                "answer = 30\n",
            ),
            (
                "d",
                "import pandas as pd\n"
                "def load_data():\n"
                "    return pd.DataFrame()\n"
                "output = 40\n",
            ),
        ]

        detector = self.make_detector()
        results = detector.compare(sources)

        self.assertEqual(len(results), 6)
        self.assertIsNotNone(detector._last_common_signatures)

        code_a, code_b = sources[0][1], sources[1][1]
        implicit = detector.detail(code_a, code_b)
        explicit = detector.detail(
            code_a,
            code_b,
            common=detector._last_common_signatures,
        )

        self.assertEqual(
            implicit["score_method"],
            "corpus_filtered_statement_evidence",
        )
        self.assertTrue(implicit["common_line_filter_applied"])
        self.assertEqual(
            implicit["similarity_score"],
            explicit["similarity_score"],
        )
        self.assertEqual(
            implicit["line_pairs"],
            explicit["line_pairs"],
        )
        self.assertEqual(
            implicit["coverage_a"],
            explicit["coverage_a"],
        )
        self.assertEqual(
            implicit["coverage_b"],
            explicit["coverage_b"],
        )

    def test_explicit_detail_context_overrides_cached_context(self):
        detector = self.make_detector()
        detector._last_common_signatures = {"SHOULD_NOT_BE_USED"}

        result = detector.detail(
            "x = 1\nprint(x)\n",
            "y = 1\nprint(y)\n",
            common=set(),
        )

        self.assertFalse(result["common_line_filter_applied"])
        self.assertEqual(
            result["score_method"],
            "pair_only_statement_evidence",
        )

    def test_explicit_pair_context_features_do_not_depend_on_other_files(self):
        estimator = FakeEstimator()
        detector = SimilarityDetector.from_components(estimator, fake_whitener(), FakeEncoder())
        a = "import pandas as pd\nnilai = pd.Series([1, 2])\nprint(nilai.mean())\n"
        b = "import pandas as pd\ndata = pd.Series([1, 2])\nprint(data.mean())\n"
        others = [f"total_{i} = {i}\nprint(nilai.mean())\n" for i in range(4)]
        detector.detail(a, b, common=set())
        assert estimator.last_features is not None
        alone = estimator.last_features.copy()
        from ml.linecover import common_evidence_signatures
        detector.detail(a, b, common=common_evidence_signatures([a, b, *others]))
        assert estimator.last_features is not None
        self.assertTrue(np.array_equal(alone, estimator.last_features))

    def test_pair_count_scales_to_seven_and_thirty_files(self):
        for count, expected in ((7, 21), (30, 435)):
            names = [
                f"mhs_{index:02d}.py"
                for index in range(1, count + 1)
            ]
            self.assertEqual(
                len(list(combinations(names, 2))),
                expected,
            )

if __name__ == "__main__":
    unittest.main()