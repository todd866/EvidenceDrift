import unittest
from math import comb
from scipy.stats import binom
from neandtail import smooth, model


class Checks(unittest.TestCase):
    def test_smooth_moments(self):
        for a, b in [(16, 17), (15, 80), (10, 60), (6, 60), (4, 120)]:
            x, w, p, f = smooth(0.767468, 0.103141, a, b)
            self.assertGreaterEqual(w.min(), 0)
            self.assertAlmostEqual(w.sum(), 1)
            self.assertAlmostEqual(w @ x, 0.767468, places=10)
            self.assertAlmostEqual(w @ ((x - 0.767468) ** 2), 0.103141**2, places=10)

    def test_perfect(self):
        x, w, p, f = model(0.767468, 0.103141, 6, 60)

        def perfect(n):
            return p**n / sum(
                comb(n, k) * p**k * (1 - p) ** (n - k)
                for k in range(n + 1)
                if 10 * k >= 3 * n
            )

        prob = f * perfect(6) + (1 - f) * perfect(60)
        self.assertAlmostEqual(prob, w[x == 1].sum())
        cdf = sum(comb(228, i) * prob**i * (1 - prob) ** (228 - i) for i in range(4))
        self.assertAlmostEqual(cdf, binom.cdf(3, 228, prob))

    def test_pixel_area(self):
        for h in range(35, 48):
            for width in range(12, 17):
                for scale in [12, 13]:
                    self.assertTrue(6 < 228 * h * width / (scale * 1000) < 15)
