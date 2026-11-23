"""Builder dataset LLM: impor jawaban LLM, penyaringan label, format CSV, determinisme."""
import csv
import tempfile
import unittest
from pathlib import Path

from ml.pair_groups import _pair_group_roots
from scripts.build_llm_dataset import build

ROOT = Path(__file__).resolve().parents[1]


def block(path, source):
    return f"===== FILE: {path} =====\n```python\n{source}```\n===== SELESAI =====\n"


class LLMDatasetTests(unittest.TestCase):
    def make(self, folder):
        u = lambda n: (ROOT / "tests" / "fixtures" / n).read_text(encoding="utf-8")
        answers = [
            block("T10_klasifikasi_kelulusan/solusi_1.py", u("mhs_01.py")),
            block("T10_klasifikasi_kelulusan/solusi_2.py", u("mhs_03.py")),
            block("T10_klasifikasi_kelulusan/solusi_3.py", u("mhs_04.py")),
            block("T10_klasifikasi_kelulusan/tulis_ulang_1.py", u("mhs_02.py")),   # setia (ganti nama)
            block("T10_klasifikasi_kelulusan/tulis_ulang_2.py", u("mhs_07.py")),   # tidak setia
            block("salah/format.py", "print(1)\n"),
            block("T02_normalisasi_encoding/solusi_1.py", "def f(:\n    pass\n"),
        ]
        (folder / "jawaban_llm").mkdir(parents=True)
        (folder / "jawaban_llm" / "gpt.txt").write_text("Penjelasan pembuka\n" + "\n".join(answers), encoding="utf-8")
        return build(folder)

    def test_build_labels_by_origin_and_filters_bad_rewrites(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            imported, pairs, notes = self.make(folder)
            self.assertEqual(imported["disimpan"], 5)
            self.assertEqual(len(imported["ditolak"]), 2)
            self.assertTrue(any("tulis_ulang_2" in n and "dibuang" in n for n in notes["T10_klasifikasi_kelulusan"]))
            names = {(Path(p["File_1"]).stem, Path(p["File_2"]).stem): p for p in pairs}
            self.assertEqual(names[("solusi_1", "tulis_ulang_1")]["Label"], 1)
            self.assertIn("level6", names[("solusi_1", "tulis_ulang_1")]["Kind"])
            self.assertEqual(names[("solusi_1", "solusi_2")]["Label"], 0)
            self.assertFalse(any("tulis_ulang_2" in p["File_2"] for p in pairs))
            for p in pairs:
                if p["Label"] == 1:
                    self.assertRegex(p["Kind"], r"level[1-6]")
            # Format kompatibel dengan loader & group split yang sudah ada.
            with (folder / "pasangan_detail.csv").open(encoding="utf-8") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), len(pairs))
            roots = _pair_group_roots(rows)
            self.assertEqual(len(set(roots.values())), 1)
            for p in pairs:
                self.assertTrue((folder / p["File_1"]).is_file() and (folder / p["File_2"]).is_file())

    def test_build_is_deterministic(self):
        outputs = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as tmp:
                self.make(Path(tmp))
                outputs.append((Path(tmp) / "pasangan_detail.csv").read_text(encoding="utf-8"))
        self.assertEqual(outputs[0], outputs[1])


if __name__ == "__main__":
    unittest.main()


class TruncatedAnswerTests(unittest.TestCase):
    def test_truncated_block_is_skipped_and_complete_rewrite_kept(self):
        from scripts.build_llm_dataset import import_answers
        code = (ROOT / "tests" / "fixtures" / "mhs_01.py").read_text(encoding="utf-8")
        text = ("===== FILE: T10_klasifikasi_kelulusan/solusi_1.py =====\n" + code[:300] + "\n"
                "===== FILE: T10_klasifikasi_kelulusan/solusi_1.py =====\n" + code +
                "===== SELESAI =====\n===== PROGRESS: T10_klasifikasi_kelulusan/solusi_1 =====\n")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "jawaban_llm").mkdir()
            (folder / "jawaban_llm" / "gpt.txt").write_text(text, encoding="utf-8")
            report = import_answers(folder)
            self.assertEqual(report["disimpan"], 1)
            saved = (folder / "sumber" / "T10_klasifikasi_kelulusan" / "solusi_1.py").read_text(encoding="utf-8")
            self.assertEqual(saved.strip(), code.strip())


class TemplateDetectionTests(unittest.TestCase):
    def test_template_generated_dataset_is_flagged(self):
        base = (ROOT / "tests" / "fixtures" / "mhs_01.py").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for t in range(3):
                topic = folder / "sumber" / f"T{t + 1:02d}_template_{t}"
                topic.mkdir(parents=True)
                for i in range(1, 5):  # "solusi independen" yang hanya beda konstanta
                    (topic / f"solusi_{i}.py").write_text(base.replace("180", str(180 + i)), encoding="utf-8")
            _imported, _pairs, notes = build(folder)
            warnings = notes["__peringatan__"]
            self.assertTrue(any("TIDAK ditulis" in w for w in warnings))
            self.assertIn("PERINGATAN", (folder / "laporan_dataset.md").read_text(encoding="utf-8"))


class TemplateModeTests(unittest.TestCase):
    def test_template_mode_relabels_and_keeps_groups_in_one_folder(self):
        sources = [ROOT / "tests" / "fixtures" / f"mhs_0{i}.py" for i in (1, 5, 7)]
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for t, src in enumerate(sources):
                base = src.read_text(encoding="utf-8")
                topic = folder / "sumber" / f"T{t + 1:02d}_tpl_{t}"
                topic.mkdir(parents=True)
                for i in range(1, 5):
                    (topic / f"solusi_{i}.py").write_text(base.replace("0", str(i), 1), encoding="utf-8")
            _imported, pairs, _notes = build(folder, mode="template")
            kinds = {p["Kind"].split("-level")[0] for p in pairs}
            self.assertIn("bungkus-ulang", kinds)
            for p in pairs:
                self.assertEqual(Path(p["File_1"]).parent, Path(p["File_2"]).parent)
                self.assertTrue((folder / p["File_1"]).is_file())
                if p["Kind"].startswith("bungkus-ulang"):
                    self.assertEqual(p["Label"], 1)
            self.assertFalse(any(p["Label"] == 0 and p["Kind"] == "independen" for p in pairs))
