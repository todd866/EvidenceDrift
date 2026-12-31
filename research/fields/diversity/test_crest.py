import unittest
from fractions import Fraction as Q

import numpy as np
from scipy.stats import f_oneway, linregress

from crest import fit, hwe


class Tests(unittest.TestCase):
    def test_synthetic(self):
        groups = ([2, 4, 7], [1, 2, 3, 6], [1, 5, 6, 7, 9])
        x = np.repeat(range(3), [len(g) for g in groups])
        y = np.concatenate(groups)
        model = linregress(x, y)
        slope, share, explained, omnibus, linear, _ = fit(
            [len(g) for g in groups],
            [np.mean(g) for g in groups],
            [np.std(g, ddof=1) for g in groups],
        )
        self.assertAlmostEqual(slope, model.slope)
        self.assertAlmostEqual(share * explained, model.rvalue**2)
        self.assertAlmostEqual(linear, model.pvalue)
        self.assertAlmostEqual(omnibus, f_oneway(*groups).pvalue)

    def test_dosage(self):
        for gg in range(19):
            n = (15 + gg, 36 - 2 * gg, gg)
            self.assertEqual(sum(n), 51)
            self.assertEqual(n[1] + 2 * n[2], 36)
            self.assertEqual(
                sum(a * b for a, b in zip(n, (271, 247, 296), strict=True)),
                12957 + 73 * gg,
            )

    def test_hwe(self):
        for n in [(24, 18, 9), (0, 34, 19), (2, 15, 21)]:
            p = Q(2 * n[0] + n[1], 2 * sum(n))
            expected = [sum(n) * v for v in (p * p, 2 * p * (1 - p), (1 - p) ** 2)]
            self.assertAlmostEqual(
                hwe(n),
                float(sum((v - e) ** 2 / e for v, e in zip(n, expected, strict=True))),
            )
