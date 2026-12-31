from fractions import Fraction
from unittest import TestCase
from math import comb
from fuegian import FULL, EXTRA, subtract, fisher, all_north


class Checks(TestCase):
    def test_denominators(self):
        self.assertEqual(list(map(sum, zip(*FULL))), [126, 83, 15, 6, 7])
        self.assertEqual(
            list(map(sum, zip(*subtract(FULL, EXTRA)))), [119, 76, 8, 3, 3]
        )

    def test_fisher(self):
        self.assertEqual(fisher(1, 10, 11, 14), Fraction(41, 14858))
        self.assertEqual(fisher(0, 2, 2, 2), Fraction(1, 3))
        self.assertEqual(fisher(0, 3, 0, 9), 1)
        for k in [4, 5]:
            self.assertEqual(fisher(k, 33, 0, 52), Fraction(comb(33, k), comb(85, k)))
            self.assertEqual(fisher(k, 33, 0, 52), fisher(0, 52, k, 33))

    def test_selection(self):
        self.assertEqual(all_north(0, 2), 1)
        self.assertEqual(all_north(1, 2), 66 / 118)
        self.assertAlmostEqual(all_north(4, 1), float(fisher(4, 33, 0, 52)))
