import os
import unittest
from pathlib import Path

import numpy as np

from qafclock import CS, TL, coast, extract, grouped, radius, routes


class Check(unittest.TestCase):
    def test_diamonds(self):
        d = extract(Path(os.environ["HUB_DIR"]) / "qfig78.jpg")
        np.testing.assert_allclose(
            d["CS"][CS == 369], [111, 122, 106, 96, 111], atol=0.4
        )
        self.assertAlmostEqual(grouped(d["TL"], TL)[21], 93.7, delta=0.2)

    def test_unequal(self):
        a = grouped(np.array([1, 1, 7]), np.array([1, 1, 2]))
        self.assertEqual(np.mean(list(a.values())), 4)

    def test_landlocked(self):
        z = np.ones((480, 480))
        z[:, :245] = -1
        d = coast(z, 0)
        z[315:320, 305:310] = -1
        self.assertEqual(d, coast(z, 0))
        v = routes(z, 0)
        self.assertTrue(24 < v[0] < 29)
        np.testing.assert_allclose(v, v[0])

    def test_radius(self):
        self.assertEqual(radius(np.array([1.0, 2.0, 3.0])), 0)
        self.assertEqual(radius(np.array([10.0, 7.0, 4.0])), 3)
