import unittest

import numpy as np

from contactland import graph, km, rates


class Checks(unittest.TestCase):
    def test_corner(self):
        y, x = np.indices((3, 4))
        ok = np.ones_like(y, bool)
        ok[0, 1] = False
        g = graph(y, x, ok)
        self.assertEqual(g[0, 5], 0)
        self.assertEqual(g[0, 6], 0)
        self.assertAlmostEqual(g[4, 10], km(1, 0, 2, 2))
        self.assertEqual((g - g.T).nnz, 0)

    def test_tied_nodes(self):
        d = np.array([[4, 3, 2], [2, 4, 6], [9, 7, 0]], float)
        floor, a = rates(d, 80, 60, 60)
        self.assertAlmostEqual(floor, 0.005)
        self.assertEqual(a[0, 0], 115)
        self.assertGreater(a[0, 2], floor)
        self.assertEqual(a[0, 3], floor)

    def test_exhaustive(self):
        d = np.random.default_rng(42).integers(1, 5000, size=(9, 300))
        floor, arr = rates(d, 83, 60, 55)
        for row, p in zip(arr, d[2:]):
            for t, score in zip((100, 110, 117), row[1:]):
                direct = (
                    min(max(a / 23, b / 28, c / (t - 83)) for a, b, c in zip(*d[:2], p))
                    * 0.025
                )
                self.assertAlmostEqual(score, direct)
                self.assertEqual(t >= row[0], bool(score == floor))
