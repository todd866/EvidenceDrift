import unittest
import numpy as np
from bankcheck import failure, bank
from fordata import best


class Closures(unittest.TestCase):
    def test_all_closures(self):
        rng = np.random.default_rng(108)
        for _ in range(60):
            a = np.triu(rng.integers(1, 8, (8, 8)), 1)
            d = a + a.T
            sizes = rng.integers(1, 6, 8)
            for minimum in (1, 4, 6):
                caps = []
                for k in range(2, len(d)):
                    left = sizes.copy()
                    left[k] = 0
                    caps.append(best(d, left, minimum)[1])
                self.assertEqual(
                    failure(d, sizes, minimum), (best(d, sizes, minimum)[1], max(caps))
                )

    def test_alternate(self):
        d = np.array([[0, 9, 2, 3], [9, 0, 2, 3], [2, 2, 0, 1], [3, 3, 1, 0]])
        self.assertEqual(failure(d, np.ones(4), 1), (2, 3))

    def test_waterline(self):
        z = np.full((800, 1400), -100)
        z[528, 1320] = z[728, 709] = 10
        z[796, 946:949] = -53
        self.assertEqual(bank(z, -53), (None, None))
        k, mask = bank(z, -54)
        self.assertEqual((k, mask.sum()), (2, 3))
