"""Kategori akhir = prediksi SVM; bukti baris hanya memicu peringatan tinjauan."""
import unittest

from ml.detector import CLASSIFICATION_METHOD, SimilarityDetector
from ml.labels import NOT_SIMILAR, VERY_SIMILAR
from tests._fakes import FakeEncoder, FakeEstimator, fake_whitener


class SVMDecidesTests(unittest.TestCase):
    def make(self, prediction):
        return SimilarityDetector.from_components(FakeEstimator(prediction), fake_whitener(), FakeEncoder())

    def test_svm_label_is_final_even_when_line_evidence_is_low(self):
        first = "def add_numbers(values):\n    return sum(values)\n"
        second = "class Library:\n    def borrow_book(self, member):\n        self.member = member\n"
        result = self.make(VERY_SIMILAR).detail(first, second)
        self.assertEqual(result["kategori"], VERY_SIMILAR)
        self.assertEqual(result["raw_svm_label"], VERY_SIMILAR)
        self.assertEqual(result["classification_method"], CLASSIFICATION_METHOD)
        self.assertIsNotNone(result["review_flag"])

    def test_identical_code_predicted_not_similar_raises_review_flag_without_override(self):
        code = ("def calculate_total(values):\n    total = sum(values) + 10\n    return total\n"
                "data = [1, 2, 3]\nhasil = calculate_total(data)\nprint(hasil)\nprint(len(data))\n")
        result = self.make(NOT_SIMILAR).detail(code, code)
        self.assertEqual(result["similarity_score"], 100.0)
        self.assertEqual(result["kategori"], NOT_SIMILAR)
        self.assertIn("Periksa manual", result["review_flag"])

    def test_consistent_prediction_has_no_review_flag(self):
        code = ("def calculate_total(values):\n    total = sum(values) + 10\n    return total\n"
                "data = [1, 2, 3]\nhasil = calculate_total(data)\nprint(hasil)\nprint(len(data))\n")
        result = self.make(VERY_SIMILAR).detail(code, code)
        self.assertIsNone(result["review_flag"])


if __name__ == "__main__":
    unittest.main()
