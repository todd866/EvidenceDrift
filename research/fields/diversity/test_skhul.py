import unittest

import numpy as np

from skhul import bounds, routes, tail


class Audit(unittest.TestCase):
    def test_ranks(self):
        self.assertEqual(tail(2, 0), 1 / 6)
        self.assertEqual(tail(2, 2), 4 / 6)
        self.assertEqual(tail(2, 4), 1)

    def test_haifa(self):
        self.assertEqual(bounds(np.array([302, 7, 3]), 11, 0, 0)[:2], (3, 13))
        self.assertEqual(bounds(np.array([302, 7, 3]), 11, 5, 0)[:2], (3, 23))

    def test_flat(self):
        z = np.ones((480, 480))
        z[:, :180] = -1
        for _, _, v in routes(
            z, 0, [0, 10], [(32.67, 35.30), (32.67, 34.97)], diagnose=False
        ):
            self.assertAlmostEqual(v[4], 0, places=5)
            self.assertAlmostEqual(v[5], 0, places=5)
