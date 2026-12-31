import unittest
from statistics import mean, stdev
from scipy.stats import linregress, norm
from profile_brow import summary, tails, pvalue


class Checks(unittest.TestCase):
    def test_summary(self):
        groups = [[2, 3, 4, 0], [4, 6, 6], [1, 2]]
        y = sum(groups, [])
        x = [i for i, g in enumerate(groups) for _ in g]
        b, a, h = summary(
            list(map(len, groups)), list(map(mean, groups)), list(map(stdev, groups))
        )
        fit = linregress(x, y)
        self.assertAlmostEqual(b, fit.slope)
        self.assertAlmostEqual(a, fit.rvalue**2)
        self.assertAlmostEqual(
            h,
            1
            - sum((v - mean(g)) ** 2 for g in groups for v in g)
            / sum((v - mean(y)) ** 2 for v in y),
        )

    def test_bound(self):
        low, high = tails("-0.048", "0.009")
        self.assertGreater(low, 6.2064e-9)
        self.assertLess(low, 2.68e-8)
        self.assertGreater(high, 2.68e-8)
        self.assertAlmostEqual(norm.isf(low / 2), 0.0485 / 0.0085)
        self.assertEqual(pvalue("1.06 × 10−9"), 1.06e-9)
