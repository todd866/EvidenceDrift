import unittest
import numpy as np
from paglicci import data, units, exact, contrasts, route


class Checks(unittest.TestCase):
    def test_units(self):
        self.assertEqual(sum(r[-1] for r in data), 61)
        self.assertEqual(len(set(r[2] for r in data)), 14)
        p, x = units(True)
        self.assertEqual(len(x), 11)
        self.assertEqual(exact(x, 3), (1, 165))
        self.assertEqual(exact(x[p >= 2], 3), (1, 10))
        self.assertEqual(min(contrasts(x), key=lambda c: c[2])[0], 6)

    def test_ties(self):
        self.assertEqual(exact([1, 1, 1, 1], 2), (6, 6))

    def test_walk(self):
        z = np.ones((4, 4))
        z[:, 3] = -1
        lat = np.arange(4)[:, None] * 0.001
        lon = lat.T
        self.assertAlmostEqual(
            route(z, lat, lon, 0, z < 0, (0, 0), 0.1), 0.22239, places=4
        )
        z[:, 1] = 50
        self.assertTrue(np.isinf(route(z, lat, lon, 0, z < 0, (0, 0), 0.1)))
