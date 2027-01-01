import os, unittest
from pathlib import Path
import numpy as np
from arabshore import source, component, region, exposure, T1, CENTER


class Coast(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.z, cls.levels, _ = source(Path(os.environ["HUB_DIR"]))

    def test_components(self):
        a = np.eye(4, dtype=bool)
        self.assertEqual(component(a, (0, 0)).sum(), 1)

    def test_vertical(self):
        a, b = T1["DCalc-2"], T1["DCalc-1"]
        self.assertAlmostEqual((a[2] - a[3]) - (b[2] - b[3]), 37.8)
        for t, _, e, h, r in T1.values():
            self.assertLess(abs((e - h) / t - r), 0.011)

    def test_brute(self):
        grid = region(self.z, 4, CENTER)
        g, xy, km, area, _ = grid
        h = self.levels[55][1]
        wet = component(g <= h, (0, -1)).ravel()
        land = component(g > h, (-1, 0)).ravel() & (km <= 30)
        keep = (xy[land] @ xy[wet].T).max(axis=1) >= np.cos(10 / 6371)
        self.assertAlmostEqual(area[land][keep].sum(), exposure(grid, h)[2, 0])

    def test_uplift(self):
        result = exposure(region(self.z), 15)
        np.testing.assert_array_equal(result[:, 0], result[:, 1])

    def test_position(self):
        for center in [CENTER, (24.36, 56.74)]:
            grid = region(self.z, 1, center)
            self.assertLess(grid[2].min(), 0.35)
            self.assertEqual(
                grid[0].ravel()[grid[2].argmin()],
                self.z[int((30 - center[0]) * 240), int((center[1] - 47) * 240)],
            )
