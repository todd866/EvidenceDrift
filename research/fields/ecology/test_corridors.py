import os
import unittest
from pathlib import Path

import numpy as np

from corridors import field, grid, levels, ocean, runs, stable


class Check(unittest.TestCase):
    def test_levels(self):
        root = Path(os.environ["CAPE_DATA"])
        mid = [levels(root)[y][0] for y in range(95, 106)]
        self.assertEqual((min(mid), max(mid)), (-34.36, -17.26))
        z, w, step = grid(root)
        d = field(z, min(mid), ocean(z, 0), step)[2]
        self.assertAlmostEqual(w[stable(z, max(mid), d, 1)].sum(), 55.09, places=2)

    def test_pond(self):
        z = np.array(
            [[4, 4, 4, 4, 4], [4, -3, 4, 2, 1], [4, 2, 4, 4, 4], [-3, -3, -3, -3, -3]]
        )
        depths = [-2, -1, 0, 1, 2]
        states = [field(z, h, ocean(z, 0), 1) for h in depths]
        for r in [1, 2, 3, 4]:
            want = np.logical_and.reduce([land & (d <= r) for land, lost, d in states])
            np.testing.assert_array_equal(want, stable(z, max(depths), states[0][2], r))
        self.assertFalse(ocean(z, 0)[1, 1])
        self.assertTrue(ocean(z, 2)[1, 1])

    def test_runs(self):
        m = np.array(
            [[False, True, False, False, False], [True, False, False, False, True]]
        )
        f, k = runs(m, np.ones_like(m), 1)
        self.assertEqual(f, 60)
        self.assertAlmostEqual(k, 2 * np.cos(np.deg2rad(35)))
