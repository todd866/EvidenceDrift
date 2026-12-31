import os
import unittest
from itertools import product
from pathlib import Path
from brittany import compare, graves, read_data, overlap


class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.fits = read_data(Path(os.environ["BRITTANY_DATA"]))

    def test_extremes(self):
        g = graves(self.rows)
        h, t = ([v for (s, _), v in g.items() if s == site] for site in "HT")
        self.assertEqual(
            [round(x * 600) for x in (sum(h), sum(t), max(h), min(t))],
            [334329, 152326, 46578, 27756],
        )
        for a, b in product(h, t):
            self.assertGreater((sum(h) - a) / 7 - (sum(t) - b) / 4, 16)

    def test_coverage(self):
        self.assertEqual(compare(self.rows)[-2:], (39, 40))
        self.assertEqual(compare([r for r in self.rows if r[5]])[:2], (3, 1))
        self.assertEqual(sum(r[5] for r in self.rows), 7)
        self.assertEqual(sum(f == "FALSE" and c < 0 for c, p, f in self.fits), 9)

    def test_bounds(self):
        self.assertTrue(overlap([0, 0, 0, 7, 5], [0, 0, 0, 5, 4]))
        self.assertFalse(overlap([0, 0, 0, 7, 5], [0, 0, 0, 4, 3]))
