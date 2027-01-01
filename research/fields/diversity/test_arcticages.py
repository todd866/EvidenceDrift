import unittest
from itertools import product
import numpy as np
from scipy.stats import false_discovery_control
import arcticages as a


class Panels(unittest.TestCase):
    def test_bins(self):
        # Independent check of every threshold configuration against SciPy.
        b = np.array(list(product(range(1, 7), repeat=5)))
        p = b / 100
        hit = false_discovery_control(p, axis=1) <= 0.05 + 1e-12
        cdf = np.tile(np.arange(1, 6) / 6, (5, 1))
        np.testing.assert_allclose(a.independent(cdf), hit.mean(axis=0))
        f, c, s, l, t = b.T
        self.assertTrue(hit[(f <= 2) & (c <= 2), 0].all())
        self.assertFalse(hit[(f > 2) & (t > 3) & (l > 5) & (s > 5), 0].any())

    def test_direct_sum(self):
        n = np.array([14, 0, 325, 81, 40])
        cdf = a.cdfs(n, 0.5, 1000)
        b = np.array(list(product(range(1, 7), repeat=5)))
        mass = np.diff(cdf, axis=1, prepend=0.0, append=1.0)
        w = mass[np.arange(5), b - 1].prod(axis=1)
        # One value just inside each bin avoids floating-point equality.
        hit = false_discovery_control((b - 0.5) / 100, axis=1) <= 0.05
        np.testing.assert_allclose(a.independent(cdf), w @ hit, atol=1e-9)
        lo, hi = a.envelope(cdf)
        self.assertLess(lo, w @ hit[:, 0])
        self.assertLess(w @ hit[:, 0], hi)

    def test_exact_zero_control_tail(self):
        # Uniform prior, zero of 999. P(zero again) = 1000/1099 for 99 new controls.
        c = a.cdfs(np.zeros(5), 1.0, 100)
        self.assertAlmostEqual(c[0, 0], 1000 / 1099)
