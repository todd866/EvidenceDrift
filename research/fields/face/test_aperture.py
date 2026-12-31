import unittest
from itertools import permutations

import numpy as np

from aperture import heights, lead, spread, union, varies


class Aperture(unittest.TestCase):
    def test_distance(self):
        h = np.arange(-1200, 1201) / 100
        for r in (20, 35, 60):
            x = np.sqrt((r + 12) ** 2 - h**2)
            for d, g in [(4.6, 3.7), (0.6, 3.7), (0.6, 6.7), (-1, 5)]:
                dist = np.hypot(x - (12 - d), h - (12 + g))
                np.testing.assert_array_equal(dist < r, lead(h, r, d, g) > 0)
            np.testing.assert_allclose(
                union(h, r, 0, 3, 1, 2),
                np.maximum(lead(h, r, 2.6, 4.7), lead(-h, r, 12.6, 8.6)),
            )

    def test_assignment(self):
        h = np.arange(-1200, 1201) / 100
        depths = spread(4, 4.6, 4.2, 2)
        gaps = spread(4, 3.7, 2.1, 2)
        totals = []
        for p in permutations(gaps):
            a = b = c = 0
            for d, g in zip(depths, p):

                def count(depth, gap):
                    return (
                        np.hypot(np.sqrt(32**2 - h**2) - 12 + depth, h - 12 - gap) < 20
                    )

                old, new, f = count(d, g), count(d - 1, g + 3), count(d - 1, g)
                a += int(new.sum()) - int(old.sum())
                b += int((old & ~new).sum())
                c += int((f & ~new).sum())
            totals.append((a, b, c))
        self.assertEqual(
            varies(4, 4.6, 4.2, 3.7, 2.1, 20, 1, 3, 2),
            [(min(t), max(t)) for t in zip(*totals)],
        )

    def test_dimensions(self):
        np.testing.assert_array_equal(
            heights([{"OBH": "30", "WMH": "26"}]), [[30, 26, 56, 4]]
        )
        self.assertEqual(
            [
                bool(lead(11, 35, d, g) > 0)
                for d, g in [(4.6, 3.7), (0.6, 3.7), (0.6, 6.7)]
            ],
            [False, True, False],
        )
