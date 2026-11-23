import unittest
from itertools import combinations
from pathlib import Path

from ml.benchmark import list_sources, load_pair_labels
from ml.labels import NOT_SIMILAR, SIMILAR, VERY_SIMILAR, clone_escalation
from ml.preprocessing import read_source

ROOT = Path(__file__).resolve().parents[1]


def _read(folder, name):
    return (ROOT / folder / name).read_text(encoding="utf-8")


class CloneEscalationTests(unittest.TestCase):
    def test_string_only_change_becomes_very_similar(self):
        label, note = clone_escalation(SIMILAR, _read("uji", "mhs_01.py"), _read("uji", "mhs_02.py"))
        self.assertEqual(label, VERY_SIMILAR)
        assert note is not None
        self.assertIn("Sangat Mirip", note)

    def test_rewritten_pair_stays_similar(self):
        label, note = clone_escalation(SIMILAR, _read("uji", "mhs_03.py"), _read("uji", "mhs_04.py"))
        self.assertEqual(label, SIMILAR)
        self.assertIsNone(note)

    def test_never_touches_not_similar(self):
        label, note = clone_escalation(NOT_SIMILAR, _read("uji", "mhs_01.py"), _read("uji", "mhs_02.py"))
        self.assertEqual(label, NOT_SIMILAR)
        self.assertIsNone(note)

    def test_benchmark_labels_respected(self):
        """Tidak ada pasangan berlabel Mirip di folder uji yang ikut naik ke Sangat Mirip."""
        for folder in ("uji",):
            sources = {p.name: read_source(p) for p in list_sources(ROOT / folder)}
            labels, _ = load_pair_labels(ROOT / folder / "labels.csv", list(sources))
            for a, b in combinations(sorted(sources), 2):
                truth = labels.get(frozenset((a, b)), NOT_SIMILAR)
                label, _ = clone_escalation(SIMILAR, sources[a], sources[b])
                if truth == SIMILAR:
                    self.assertEqual(label, SIMILAR, f"{folder}: {a} vs {b}")
                if truth == VERY_SIMILAR:
                    self.assertEqual(label, VERY_SIMILAR, f"{folder}: {a} vs {b}")

    def test_tiny_files_not_escalated(self):
        label, _ = clone_escalation(SIMILAR, "x = 1\nprint(x)\n", "y = 2\nprint(y)\n")
        self.assertEqual(label, SIMILAR)


if __name__ == "__main__":
    unittest.main()
