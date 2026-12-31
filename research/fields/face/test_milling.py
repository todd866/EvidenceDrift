import unittest

from scipy.stats import ttest_ind_from_stats

import milling as m


class Tests(unittest.TestCase):
    def test_window(self):
        a, b = m.meal("pounded", "sliced", 0.25)
        result = []
        for p in range(101):
            c, d = m.meal("sliced", "pounded", p / 100)
            if c < a and d > b:
                result.append(p)
        self.assertEqual(result, list(range(42, 76)))
        self.assertAlmostEqual(m.meal("sliced", "raw", 0.5)[1] - b, 0.975)

    def test_intervals(self):
        for row in m.SHAPE.values():
            a, s, b, r = row
            point, lo, hi = m.limits(row)
            self.assertAlmostEqual(point, (lo + hi) / 2)
            for k in (1, 7):
                upper = m.limits(row, k)[2]
                test = ttest_ind_from_stats(
                    a - upper, s, m.N, b, r, m.N, equal_var=False
                )
                self.assertAlmostEqual(test.pvalue, 0.05 / k)

    def test_corr(self):
        self.assertAlmostEqual(m.change(m.FORCE, 0)[0], 192.2)
        for endpoint in [m.FORCE, m.REST, m.BITE]:
            expected = m.limits(
                tuple(n for a, s, b, r in endpoint for n in (b - a, abs(s - r)))
            )
            for x, y in zip(expected, m.change(endpoint, 1)):
                self.assertAlmostEqual(x, y)
