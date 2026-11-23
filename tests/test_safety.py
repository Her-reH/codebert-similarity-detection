"""Keamanan deteksi: penjaga input, template, kode umum kelas, jaring pengaman, performa."""
import time
import unittest

from ml.detector import SimilarityDetector
from ml.labels import NOT_SIMILAR, SIMILAR, VERY_SIMILAR, structural_escalation
from ml.submission_guard import SubmissionIssue, check_source, strip_template, template_signatures
from tests._fakes import FakeEncoder, FakeEstimator, fake_whitener

BODY = "".join(f"nilai_{i} = hitung({i}, faktor={i + 1})\nprint('langkah {i}', nilai_{i})\n" for i in range(8))


class GuardTests(unittest.TestCase):
    def test_invalid_submissions_raise_clear_issue(self):
        for text, code in (("", "kosong"), ("  \n", "kosong"), ("# komentar saja\n", "tanpa_kode"),
                           ("x = 1\x00\n", "biner"), ("x = 1\n" * 9000, "terlalu_besar")):
            with self.assertRaises(SubmissionIssue) as ctx:
                check_source(text)
            self.assertEqual(ctx.exception.code, code)

    def test_short_submission_is_flagged(self):
        self.assertTrue(check_source("print('hai')\n").short)
        self.assertFalse(check_source(BODY).short)

    def test_batch_survives_bad_submission(self):
        detector = SimilarityDetector.from_components(FakeEstimator(0), fake_whitener(), FakeEncoder())
        results = detector.compare([(1, BODY), (2, ""), (3, BODY.replace("nilai", "skor")), (4, "# kosong\n")])
        self.assertEqual(len(results), 1)
        self.assertEqual({sid for sid, _code, _msg in detector.last_skipped}, {2, 4})

    def test_large_file_is_fast(self):
        big = BODY * 120
        detector = SimilarityDetector.from_components(FakeEstimator(0), fake_whitener(), FakeEncoder())
        start = time.time()
        detector.detail(big, big + "x = 1\n")
        self.assertLess(time.time() - start, 30)


class TemplateTests(unittest.TestCase):
    TEMPLATE = "import pandas as pd\nprint('DATA MAHASISWA')\ndata = pd.read_csv('nilai.csv')\n"

    def test_template_lines_removed_including_short_exact_statements(self):
        student = self.TEMPLATE + BODY
        stripped, removed = strip_template(student, template_signatures([self.TEMPLATE]))
        self.assertEqual(removed, 3)
        self.assertNotIn("DATA MAHASISWA", stripped)
        self.assertIn("nilai_0", stripped)

    def test_only_template_is_rejected(self):
        with self.assertRaises(SubmissionIssue):
            check_source(self.TEMPLATE, template_signatures([self.TEMPLATE]))


class EscalationTests(unittest.TestCase):
    def test_escalation_only_raises_and_needs_all_conditions(self):
        self.assertEqual(structural_escalation(NOT_SIMILAR, 0.5, 70, 55, 20, 20)[0], SIMILAR)
        self.assertEqual(structural_escalation(NOT_SIMILAR, 0.5, 70, 40, 20, 20)[0], NOT_SIMILAR)
        self.assertEqual(structural_escalation(NOT_SIMILAR, 0.5, 70, 55, 5, 20)[0], NOT_SIMILAR)
        self.assertEqual(structural_escalation(VERY_SIMILAR, 0.0, 0, 0, 20, 20)[0], VERY_SIMILAR)

    def test_escalated_pair_reports_raw_svm_and_reason(self):
        detector = SimilarityDetector.from_components(FakeEstimator(0), fake_whitener(), FakeEncoder())
        other = BODY + "".join(f"tambahan_{i} = {i}\n" for i in range(3))
        result = detector.detail(BODY, other, common=set())
        self.assertEqual(result["raw_svm_label"], NOT_SIMILAR)
        self.assertEqual(result["kategori"], SIMILAR)
        self.assertEqual(result["classification_reason"], "structural_escalation")
        self.assertIn("Dinaikkan", result["review_flag"])


if __name__ == "__main__":
    unittest.main()


class LiteralEscalationTests(unittest.TestCase):
    def test_rare_shared_literals_raise_only_with_enough_evidence(self):
        from ml.labels import literal_escalation
        self.assertEqual(literal_escalation(NOT_SIMILAR, 8, 0.4, 0.35, 7)[0], SIMILAR)
        self.assertEqual(literal_escalation(NOT_SIMILAR, 8, 0.4, 0.35, 3)[0], NOT_SIMILAR)   # kelas terlalu kecil
        self.assertEqual(literal_escalation(NOT_SIMILAR, 3, 0.4, 0.35, 7)[0], NOT_SIMILAR)   # literal terlalu sedikit
        self.assertEqual(literal_escalation(NOT_SIMILAR, 8, 0.4, 0.10, 7)[0], NOT_SIMILAR)   # alur berbeda
        self.assertEqual(literal_escalation(VERY_SIMILAR, 0, 0, 0, 7)[0], VERY_SIMILAR)

    def test_class_wide_literals_are_not_rare(self):
        from ml.literal_evidence import LiteralContext
        shared = "kolom = ['ipk', 'kehadiran']\njumlah = 180\n"
        ctx = LiteralContext([shared + f"x = {i}.5\n" for i in range(6)])
        count, _jac, _ex = ctx.shared(shared + "x = 0.5\n", shared + "x = 1.5\n")
        self.assertEqual(count, 0)
