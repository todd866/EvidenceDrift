import unittest
from fractions import Fraction
from itertools import product

import hearths as h


class Check(unittest.TestCase):
    def test_original(self):
        self.assertEqual(h.pool(h.ROWS + (h.BORDER, h.LOOSE)), (111945, 6536, 326))
        self.assertTrue(h.ordered(h.ROWS))
        for loose, border in product(range(9), [1, 4]):
            rows = list(h.ROWS)
            for j, r in [(loose, h.LOOSE), (border, h.BORDER)]:
                rows[j] = h.pool([rows[j], r])
            self.assertTrue(h.ordered(rows))
        self.assertTrue(all(x > y for x, y in h.split_bounds(h.ROWS)))

    def test_thresholds(self):
        a = h.pool(h.ROWS[:3])
        c = h.pool(h.ROWS[6:])
        for n in (4829, 4830):
            self.assertEqual(h.mean((a[0], a[1] + n, 0)) <= h.mean(c), n == 4830)
        target = 10 * h.threshold(a, c, 16) - 8041
        self.assertLess(Fraction(30276), target)
        self.assertLessEqual(target, 30277)

    def test_space(self):
        from math import factorial

        self.assertEqual(len(set(h.partitions())), 1680)
        counts, total = h.scan()
        self.assertEqual(counts, [4 * factorial(3) ** 3] * 3)
        self.assertEqual(total, 2592)
