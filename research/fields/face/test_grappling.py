import unittest
from itertools import product
import numpy as np
from grappling import bounds, interval, split


class Cases(unittest.TestCase):
    def test_bounds(self):
        for loss, k, s, b in product(range(5), repeat=4):
            scores = [
                x
                for x, y, z in product(range(5), repeat=3)
                if x + y + z == loss
                and abs(x - k) + abs(y - s) + abs(z - b) == abs(loss - k - s - b)
            ]
            self.assertEqual(bounds(loss, k, s, b), (min(scores), max(scores)))

    def test_weights(self):
        w = np.array([1.0, -3.0, 2.0])
        lo = np.array([1, 0, 3])
        hi = np.array([3, 5, 4])
        scores = [w @ a for a in product(*zip(lo, hi))]
        self.assertEqual(interval(w, lo, hi), (min(scores), max(scores)))

    def test_ols(self):
        x = np.random.default_rng(99).normal(size=(80, 17))
        x[:, 0] = 1
        x[:, 12] = 20
        out = split(x)
        for i in range(4):
            design = np.column_stack([x[:, :8], x[:, 8 + i]])
            for j, y in enumerate([x[:, 13], -x[:, 14] / 20]):
                slope = np.linalg.lstsq(design, y, rcond=None)[0][-1]
                self.assertAlmostEqual(out[i, j], 100 * slope * x[:, 8 + i].std())
