import unittest
from jomon import overlap, cells, F
from math import comb


class Checks(unittest.TestCase):
    def test_totals(self):
        self.assertEqual(
            [sum(c[i] for c in cells) for i in range(3, 10)], [36, 3, 10, 5, 8, 5, 2]
        )

    def test_pooled(self):
        self.assertEqual(
            overlap(), (2, F(40, 39), 1 - F(comb(31, 5) + 8 * comb(31, 4), comb(39, 5)))
        )

    def test_matched(self):
        self.assertEqual(overlap((0, 1, 2)), (2, 1, F(2, 9)))
        for omit in (True, False):
            self.assertEqual(
                overlap((0, 1, 2), True, omit), (1, F(2, 3), 1 - F(2, 3) * F(4, 6))
            )
