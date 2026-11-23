import unittest

from ml.cross_negatives import cross_assignment_negatives


class CrossNegativeTests(unittest.TestCase):
    def setUp(self):
        self.pairs, self.groups = [], []
        for g in range(6):
            files = [f"soal{g}/a.py", f"soal{g}/b.py", f"soal{g}/c.py"]
            for a, b in [(files[0], files[1]), (files[1], files[2])]:
                self.pairs.append((a, b))
                self.groups.append(f"g{g}")
        self.train = [i for i, g in enumerate(self.groups) if g in {"g0", "g1", "g2"}]
        self.test = [i for i, g in enumerate(self.groups) if g in {"g3", "g4", "g5"}]

    def test_pairs_come_from_different_groups_in_same_split(self):
        result = cross_assignment_negatives(self.pairs, self.groups, self.train, 10, seed=1)
        self.assertEqual(len(result), 10)
        allowed = {key for i in self.train for key in self.pairs[i]}
        for a, b, _ in result:
            self.assertIn(a, allowed)
            self.assertIn(b, allowed)
            self.assertNotEqual(a.split("/")[0], b.split("/")[0])

    def test_no_duplicates_and_reproducible(self):
        first = cross_assignment_negatives(self.pairs, self.groups, self.test, 8, seed=7)
        second = cross_assignment_negatives(self.pairs, self.groups, self.test, 8, seed=7)
        self.assertEqual(first, second)
        self.assertEqual(len({frozenset(p[:2]) for p in first}), len(first))

    def test_zero_count(self):
        self.assertEqual(cross_assignment_negatives(self.pairs, self.groups, self.train, 0), [])


if __name__ == "__main__":
    unittest.main()
