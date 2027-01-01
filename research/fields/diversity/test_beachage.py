import unittest
import numpy as np
from itertools import combinations_with_replacement
from beachage import extrema, quant


class TestShells(unittest.TestCase):
    def test_interpolation(self):
        for n in [10, 15]:
            ages = np.arange(n) ** 2
            for q in [0.025, 0.5, 0.975]:
                self.assertAlmostEqual(quant(n, q) @ ages, np.quantile(ages, q))

    def test_gap(self):
        self.assertEqual(extrema(3, 0, 20, 40, 15, 0), [3, 3])
        self.assertEqual(extrema(5, 0, 4, 8, 12, 0.025), [0, 0])

    def test_small_grid(self):
        for mid in [3, 6, 9]:
            lo, hi = extrema(5, 0, mid, 12, 5, 0)
            feasible = []
            for x in combinations_with_replacement(range(13), 5):
                if (x[0], x[2], x[-1]) == (0, mid, 12):
                    feasible.append(int(np.sum(np.subtract.outer(x, x) >= 5)))
            self.assertLessEqual(lo, min(feasible))
            self.assertGreaterEqual(hi, max(feasible))
