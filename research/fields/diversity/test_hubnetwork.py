import unittest
import numpy as np
from hubnetwork import fit, match, routes


class Network(unittest.TestCase):
    def test_exact_mixture_and_holdout(self):
        rng = np.random.default_rng(77)
        x = rng.uniform(0, 100, (2, 40))
        age = rng.uniform(1000, 30000, 40)
        y = 2 + np.log1p(age / 1000) + np.array([0.25, 0.75]) @ x
        test = np.arange(40) < 12
        pred, p = fit(age, y, x, test)
        np.testing.assert_allclose(pred[:, 2], y[test])
        self.assertAlmostEqual(p, 0.75)
        y[test] += 700
        pred2, p2 = fit(age, y, x, test)
        np.testing.assert_allclose(pred2, pred)
        self.assertAlmostEqual(p2, p)

    def test_indistinguishable(self):
        a = np.arange(1.0, 11)
        x = np.array([a, a + 5])
        np.testing.assert_array_equal(routes(x), [a + 2.5, a])
        for z in routes(x):
            _, r, p = match(np.eye(2), x, z, 0.8)
            self.assertAlmostEqual(r, 1)
            self.assertAlmostEqual(p, 0.5, places=6)

    def test_oracle(self):
        rng = np.random.default_rng(6)
        x = np.array([[1.0, 2, 3, 4]])
        z = np.array([1.0, 2, 4, 3])
        _, _, expected = match(np.eye(1), x, z, 0.8)
        m = 0.8 * (x[0] - x.mean()) / x.std()
        n = 0.8 * (z - z.mean()) / z.std()
        samples = n + 0.6 * rng.normal(size=(100000, 4))
        self.assertLess(abs(np.mean(samples @ (n - m) > 0) - expected), 0.006)
