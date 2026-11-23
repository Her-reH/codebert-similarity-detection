
"""Regression tests for SVM-primary HTML report wording and compatibility."""
import unittest

from lihat import build_html

def make_pair(category, label, *, include_legacy_cosine=False):
    codebert = {
        "cosine_similarity": 0.99,
        "combined_similarity_score": 25.0,
    }
    if include_legacy_cosine:
        codebert["cosine_value"] = 0.99

    return {
        "file_a": "a.py",
        "file_b": "b.py",
        "code_a": "x = 1\n",
        "code_b": "x = 1\n",
        "prediction": {
            "category": category,
            "label": label,
            "svm_raw_category": category,
            "classification_method": "svm_whitened_codebert",
        },
        "codebert": codebert,
        "line_evidence": {
            "coverage_a_percent": 10.0,
            "coverage_b_percent": 10.0,
            "mean_coverage_percent": 10.0,
            "matched_line_count": 1,
            "matched_ranges": [],
            "matched_lines": [],
        },
    }

class SVMReportLabelTests(unittest.TestCase):
    def test_report_shows_all_three_classes_including_zero_count(self):
        html = build_html(
            [
                make_pair("Tidak Mirip", 0),
                make_pair("Sangat Mirip", 2),
            ],
            "uji",
            "2026-11-17",
        )
        self.assertIn(
            "<label>Tidak Mirip</label><strong>1</strong>",
            html,
        )
        self.assertIn(
            "<label>Mirip</label><strong>0</strong>",
            html,
        )
        self.assertIn(
            "<label>Sangat Mirip</label><strong>1</strong>",
            html,
        )
        self.assertIn("Kategori dengan jumlah 0", html)

    def test_combined_score_is_never_described_as_final_decision(self):
        html = build_html(
            [make_pair("Mirip", 1)],
            "uji",
            "2026-11-17",
        )
        self.assertIn("prediksi SVM tiga kelas", html)
        self.assertIn("StandardScaler", html)
        self.assertIn(
            "bukan prediksi kelas SVM atau probabilitas",
            html,
        )
        self.assertNotIn(
            "Kategori akhir ditentukan oleh skor bukti",
            html,
        )
        self.assertNotIn("Ambang kategori:", html)

    def test_report_accepts_cosine_similarity_without_legacy_cosine_value(self):
        html = build_html(
            [make_pair("Tidak Mirip", 0)],
            "uji",
            "2026-11-17",
        )
        self.assertIn("0.9900", html)

if __name__ == "__main__":
    unittest.main()