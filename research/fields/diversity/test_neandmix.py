import unittest
import numpy as np
from neandmix import model, fit, atoms


class Check(unittest.TestCase):
    def test_cutoff(self):
        for n in range(4, 121):
            x, w = atoms(n, 0.71)
            self.assertGreaterEqual(x.min(), 0.3)
            self.assertLess(x.min() - 1 / n, 0.3)
            self.assertAlmostEqual(w.sum(), 1)

    def test_moments(self):
        for m, s in [(0.688625, 0.076035), (0.767468, 0.103141)]:
            k = int(m * (1 - m) / s**2)
            for pair in [(k, k + 1), (15, 80), (10, 60), (6, 60), (4, 120)]:
                x, w, _, _ = model(m, s, *pair)
                self.assertAlmostEqual(x @ w, m, places=10)
                self.assertAlmostEqual(w @ ((x - m) ** 2), s * s, places=10)
                self.assertGreaterEqual(w.min(), 0)

    def test_direct_updates(self):
        x = np.array(
            [0.35, 0.42, 0.49, 0.59, 0.63, 0.69, 0.76, 0.78, 0.85, 0.86, 0.92, 0.95]
        )
        for pooled in [True, False]:
            a, b, s, w = 0.3, 0.7, 0.1, 0.5
            for _ in range(1000):
                l = w * np.exp(-0.5 * ((x - a) / s) ** 2)
                h = (1 - w) * np.exp(-0.5 * ((x - b) / s) ** 2)
                q = l / (l + h)
                a = np.average(x, weights=q)
                b = np.average(x, weights=1 - q)
                w = q.mean()
                v = np.average((x - b) ** 2, weights=1 - q)
                s = np.sqrt(
                    w * np.average((x - a) ** 2, weights=q) + (1 - w) * v
                    if pooled
                    else v
                )
            gain, weight, lo, hi, _ = fit(x, np.ones(len(x)) / len(x), pooled)
            self.assertTrue(np.allclose([w, a, b], [weight, lo, hi], atol=1e-6))
            self.assertAlmostEqual(
                gain, 1 + 2 * np.log(x.std() / s) + 2 * np.log(l + h).mean(), places=6
            )
