import unittest
from jumps import relative, margin, dose
from statistics import stdev


class Check(unittest.TestCase):
    def test_summed(self):
        phases = [[1, 4, 7], [2, 4, 6], [1, 2, 3]]
        totals = list(map(sum, zip(*phases)))
        self.assertEqual(
            dose([(sum(g) / 3, stdev(g)) for g in phases + [totals]]), (0, 0)
        )

    def test_percent(self):
        a, b = (226, 46, 38, 53), (228, 48, 41, 56)
        low, high = relative(a, b, 1)
        self.assertAlmostEqual(high, 100 * (46.5 / 225.5 - 47.5 / 228.5))
        self.assertLess(low, high)
        self.assertLess(high, 0)

    def test_covariance(self):
        a, b = (888, 141, 124, 159), (922, 95, 77, 114)
        self.assertEqual(margin(a, b, 1), 37)
        for i in range(-100, 101):
            self.assertLessEqual(
                (18**2 + 19**2 - 2 * i / 100 * 18 * 19) ** 0.5, margin(a, b, 1)
            )
