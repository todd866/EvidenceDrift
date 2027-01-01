import unittest
import numpy as np
from ustspan import candidates, segment, spans, curvature, gain, best


class TestSpan(unittest.TestCase):
    def test_windows(self):
        r = np.arange(10, 251, 5)
        for width in [1, 5, 9, 17, 25]:
            b = candidates(r, width, 111)
            self.assertTrue(len(b) > 0 and np.all(b >= 0))
            np.testing.assert_allclose(b.sum(axis=1), 1)
            np.testing.assert_allclose(segment(r, b), 111)
        b = candidates(r, 0, 0)
        self.assertEqual(len(b), 49 * 50 // 2)
        d = np.linspace(0.0002, 0.1, 80)
        X = np.exp(-d[:, None] * r)
        X -= X.mean(axis=0)
        np.testing.assert_allclose(best(X, X @ (b[-4] * 2), b), b[-4] * 2)

    def test_excess(self):
        x = np.array([0.01, 0.003, 0.006])
        d = np.array([0, 0.001, 0.006, 0.02])
        np.testing.assert_allclose(
            spans(x, d), np.maximum(0, x[:, None] - d).sum(axis=0)
        )

    def test_curves(self):
        d = np.linspace(0.002, 0.1, 980)
        y = np.exp(-d * 91)
        z = np.exp(-d * 21.8) + np.exp(-d * 206)
        vals = curvature(d, np.array([y, z, 5 * z + 2]))
        self.assertLessEqual(vals[0], 1e-10)
        self.assertGreater(vals[1], 0)
        self.assertAlmostEqual(vals[1], vals[2])

    def test_gain(self):
        x = np.array([[0.01] * 125, [0.001] * 115 + [0.1] * 10])
        a, b = gain(x)
        self.assertAlmostEqual(a, 0)
        self.assertGreater(b, 100)
