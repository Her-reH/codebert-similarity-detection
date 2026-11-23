"""Generator benchmark: kode tetap valid, label konsisten, keyword argument aman."""
import ast
import csv
import tempfile
import unittest
from pathlib import Path

from scripts.generate_benchmark import generate, make_variant, pair_label

BASE_A = '''import numpy as np
from sklearn.linear_model import LogisticRegression, LinearRegression

jumlah = 20
data = np.arange(jumlah)
batas = 5
skor = data * 2
skor = skor + 1
lulus = (skor >= batas) & (data > 1)
model = LogisticRegression(max_iter=100)
print("jumlah", jumlah)
print(skor[:3])
total = int(lulus.sum())
rata = float(skor.mean())
print(total)
print(rata)
print(batas)
'''
BASE_B = '''import random

random.seed(3)
angka = [random.randint(1, 9) for _ in range(10)]
genap = [x for x in angka if x % 2 == 0]
jumlah_genap = len(genap)
terbesar = max(angka)
print(angka)
print(jumlah_genap)
print(terbesar)
print(sum(angka))
'''


class GeneratorTests(unittest.TestCase):
    def test_every_variant_is_valid_python_and_keeps_keyword_arguments(self):
        for transforms in (("format", "rename"), ("format", "comments"),
                           ("import_order", "swap_statements", "minor_syntax"),
                           ("rename", "wrap_tail", "swap_statements", "logic", "comments")):
            text, _applied = make_variant(BASE_A, transforms, seed=7)
            ast.parse(text)
            self.assertIn("max_iter=100", text)
            self.assertIn("LogisticRegression", text)

    def test_rename_changes_local_names_only(self):
        text, applied = make_variant(BASE_A, ("rename",), seed=1)
        self.assertIn("rename", applied)
        self.assertNotIn("jumlah =", text)
        self.assertIn("np.arange", text)

    def test_labels_follow_highest_level_rule(self):
        v = lambda base, level: {"base": base, "level": level}
        self.assertEqual(pair_label(v("B1", 0), v("B1", 3)), 2)
        self.assertEqual(pair_label(v("B1", 2), v("B1", 4)), 1)
        self.assertEqual(pair_label(v("B1", 6), v("B2", 0)), 0)

    def test_generate_writes_labels_and_verified_behavior(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "a.py").write_text(BASE_A, encoding="utf-8")
            (root / "b.py").write_text(BASE_B, encoding="utf-8")
            records = generate([root / "a.py", root / "b.py"], root / "out", seed=1, verify_run=True)
            self.assertEqual(len(records), 10)
            self.assertTrue(all(r["behavior_same"] is True for r in records))
            with (root / "out" / "labels.csv").open(encoding="utf-8") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 20)  # 2 kelompok x C(5,2) pasangan positif
            self.assertEqual({row["label"] for row in rows}, {"1", "2"})


if __name__ == "__main__":
    unittest.main()
