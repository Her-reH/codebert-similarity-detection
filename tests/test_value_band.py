import unittest

from ml.labels import NOT_SIMILAR, SIMILAR, VERY_SIMILAR, band_review_note, value_band


class ValueBandTests(unittest.TestCase):
    def test_band_boundaries(self):
        self.assertEqual(value_band(29.99), NOT_SIMILAR)
        self.assertEqual(value_band(30.0), SIMILAR)
        self.assertEqual(value_band(79.99), SIMILAR)
        self.assertEqual(value_band(80.0), VERY_SIMILAR)

    def test_note_only_when_svm_and_band_disagree(self):
        self.assertIsNone(band_review_note(VERY_SIMILAR, 100.0))
        self.assertIsNone(band_review_note(SIMILAR, 30.85))
        note = band_review_note(SIMILAR, 92.0)
        assert note is not None
        self.assertIn("Sangat Mirip", note)
        self.assertIn("Periksa manual", note)


if __name__ == "__main__":
    unittest.main()
