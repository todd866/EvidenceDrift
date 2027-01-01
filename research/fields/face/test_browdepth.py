from fractions import Fraction as F
from itertools import product
import unittest
import browdepth as b


class Depth(unittest.TestCase):
    def setUp(self):
        self.rows = [tuple(F(x, 1000) for x in row) for row in b.ROWS.values()]

    def test_rounding(self):
        for row in self.rows:
            d = F(1, 2000)
            x, y, z, g, a, v = row
            lower = b.extreme(row, d)
            self.assertGreater(lower, 0)
            intervals = [b.bounds(g, a, x, d), b.bounds(v, a, z, d)]
            self.assertGreater(intervals[0][0], intervals[1][1])
            for ds in product([-d, d], repeat=6):
                X, Y, Z, G, A, V = [i + j for i, j in zip(row, ds)]
                self.assertGreaterEqual(b.det(X, Y, Z), lower)
                for r, (lo, hi) in zip(
                    [b.partial(G, A, X), b.partial(V, A, Z)], intervals
                ):
                    self.assertLessEqual(lo, r)
                    self.assertLessEqual(r, hi)

    def test_bracket(self):
        for row in self.rows:
            lo, hi = b.movement(row)
            self.assertEqual(hi, lo + 1)
            self.assertGreater(b.extreme(row, F(lo, 10**6)), 0)
            self.assertLessEqual(b.extreme(row, F(hi, 10**6)), 0)

    def test_compatible_example(self):
        # Independent standardized A and B combined as G=(3A+4B)/5.
        x, y, z = F(3, 5), F(4, 5), 0
        self.assertEqual(b.det(x, y, z), 0)
        a, v = F(1, 2), F(1, 3)
        g = x * a + y * v
        self.assertAlmostEqual(b.partial(g, a, x), b.partial(v, a, z))
        self.assertAlmostEqual(b.partial(a, g, x), -b.partial(v, g, y))
