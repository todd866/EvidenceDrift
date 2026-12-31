from unittest import TestCase
import os
from shelfarea import R, Path, grid, field, levels, totals, ocean, np


class Cape(TestCase):
    def test_lake(self):
        z = np.ones((5, 5))
        z[-1] = -1
        z[1, 2] = -1
        wet = ocean(z, 0)
        self.assertEqual(wet.sum(), 5)
        z[2:4, 2] = -1
        self.assertEqual(ocean(z, 0).sum(), 8)

    def test_distance(self):
        z = np.array([[8, 6, 3, 5], [2, 1, -1, 0], [-5, -2, -4, -1], [-6, -6, -6, -6]])
        land, lost, d = field(z, -3, ocean(z, 0), 1)
        for i, j in np.ndindex(z.shape):
            self.assertAlmostEqual(
                d[i, j],
                min(
                    np.hypot(i - a, (j - b) * np.cos(np.deg2rad(35)))
                    for a, b in np.argwhere(z <= -3)
                ),
            )
        self.assertEqual(lost.sum(), 4)

    def test_area(self):
        path = Path(os.environ["CAPE_DATA"])
        z, w, step = grid(path)
        self.assertAlmostEqual(
            w.sum(),
            R**2 * np.deg2rad(6) * (np.sin(np.deg2rad(37)) - np.sin(np.deg2rad(33))),
            places=6,
        )
        a = field(z, levels(path)[100][0], ocean(z, 0), step)
        _, b, i = totals(*a, w, 1)
        _, c, j = totals(*a, w, 10)
        self.assertTrue(0.78 < i / b < 0.79)
        self.assertTrue(0.06 < (j - i) / (c - b) < 0.07)
        self.assertEqual(round(i), 486)
        self.assertEqual(round(j), 891)
