import unittest
import numpy as np
from scipy.stats import poisson
from neandspan import ceiling, contrast, interval, simulate, tracts, run


class TestDuration(unittest.TestCase):
    def test_exact_poisson(self):
        for x, y in [(2.0, 2.0), (1.0, 4.0), (0.4, 0.6)]:
            a, b = np.array([x]), np.array([y])
            p, q = poisson.pmf(np.arange(100), x), poisson.pmf(np.arange(100), y)
            exact = np.maximum(p, q).sum() / 2
            d = contrast(a, b)
            self.assertAlmostEqual(np.sqrt(p * q).sum(), np.exp(-d / 2))
            self.assertLessEqual(exact, ceiling(d) + 1.0e-12)
            est, se = simulate(a, b, 13)
            self.assertLessEqual(abs(est - exact), 5 * se + 1.0e-10)

    def test_moments(self):
        for n in [2, 3]:
            t, w = interval(100, 120, n)
            for k in range(2 * n):
                target = 0 if k % 2 else 1 / (k + 1)
                self.assertAlmostEqual(w @ (((t - 110) / 10) ** k), target)

    def test_totals(self):
        for age in [52, 80]:
            edges = np.array([0, 0.05, 0.1, np.inf])
            g = 40 * (110 - age)
            v = tracts(110, age, 0.005, edges)
            self.assertAlmostEqual(v.sum(), 0.3 * g)
            self.assertAlmostEqual(v[1:].sum(), 0.3 * g * np.exp(-g * 0.0005))

    def test_noise(self):
        a = run(100, 120, background=False)
        b = run(100, 120, background=True)
        self.assertTrue(np.all(b[4] <= a[4] + 1.0e-12))
        np.testing.assert_allclose(b[4], b[-1].sum(0))
