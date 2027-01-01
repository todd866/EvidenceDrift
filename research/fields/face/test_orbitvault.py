import os
import unittest
from pathlib import Path
from orbitvault import EYE, VAULT, cols, read, passed, anatomy, ld


class Labels(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a, cls.b, cls.d = read(Path(os.environ["ORBITVAULT_INPUT"]))

    def test_adjustment(self):
        for j in cols:
            pairs = sorted((y[j + 4], y[j + 5]) for y in self.b if y[j] is not None)
            tail = 1
            for i, (p, q) in reversed(list(enumerate(pairs, 1))):
                tail = min(tail, len(pairs) * p / i)
                self.assertAlmostEqual(q, tail, places=12)

    def test_sizes(self):
        self.assertEqual(max(x[6] for x in self.a), 50662)
        self.assertEqual(sum(x[6] > 50622 for x in self.a), 446)

    def test_cross_table(self):
        for exact, expected in [(False, [42, 1, 2, 0]), (True, [37, 1, 1, 0])]:
            table = [0] * 4
            for x, y in zip(self.a, self.b):
                if passed(y, exact):
                    regions = anatomy(x)
                    table[2 * (EYE not in regions) + (VAULT not in regions)] += 1
            self.assertEqual(table, expected)
        hits = [
            x[2]
            for x, y in zip(self.a, self.b)
            if passed(y, True) and x[11] in (EYE, VAULT)
        ]
        self.assertEqual(set(hits), {"rs9557284", "rs2247822"})

    def test_ld(self):
        self.assertEqual(ld(b"0011", b"1100"), 1)
        self.assertIsNone(ld(b"1111", b"1010"))
        self.assertEqual(ld(b"0011", b"1010"), 0)
