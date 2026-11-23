"""Normalisasi preprocessing dan layout 12 fitur pasangan."""
import unittest

from ml.detector import SimilarityDetector
from ml.feature_engineering import FEATURE_NAMES
from ml.labels import NOT_SIMILAR
from ml.preprocessing import preprocess
from tests._fakes import FakeEncoder, FakeEstimator, fake_whitener


class NormalizedFeatureTests(unittest.TestCase):
    def test_identifier_renaming_and_docstrings_are_normalized_before_embedding(self):
        source_a = ('"""first module docs"""\ndef calculate_total(values):\n'
                    '    """first function docs"""\n    result = sum(values)\n    return result\n')
        source_b = ('"""second module docs"""\ndef compute_amount(items):\n'
                    '    """second function docs"""\n    output = sum(items)\n    return output\n')
        self.assertEqual(preprocess(source_a), preprocess(source_b))
        self.assertNotIn("module docs", preprocess(source_a))

    def test_svm_receives_twelve_features(self):
        estimator = FakeEstimator(NOT_SIMILAR)
        detector = SimilarityDetector.from_components(estimator, fake_whitener(), FakeEncoder())
        result = detector.detail("def f(v):\n    return sum(v) + 10\n", "def g(i):\n    return sum(i) + 10\n")
        assert estimator.last_features is not None
        self.assertEqual(estimator.last_features.shape, (1, len(FEATURE_NAMES)))
        self.assertEqual(len(FEATURE_NAMES), 12)
        self.assertEqual(tuple(result["pair_feature_metrics"]), FEATURE_NAMES)
        self.assertEqual(result["kategori"], NOT_SIMILAR)


if __name__ == "__main__":
    unittest.main()
