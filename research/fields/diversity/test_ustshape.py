import unittest
import numpy as np
from ustshape import D, rates, summary


class Shape(unittest.TestCase):
    def test_exact(self):
        y = np.exp(-D * 111)
        z = summary(np.stack([y, 3 * y - 1]))
        np.testing.assert_array_equal(z[:, :6], 111)
        np.testing.assert_allclose(z[0], z[1])

    def test_pair(self):
        y = 0.3 * np.exp(-D * 21.8) + 0.7 * np.exp(-D * 206)
        z = summary(y[None, :])[0]
        self.assertAlmostEqual(z[6], 1.0)
        self.assertGreater(z[0], z[5])

    def test_free_offset(self):
        x = D[:981]
        y = 2 * np.exp(-x * 218) + np.cos(x * 1200) * 0.001 + 3

        def error(r):
            a = np.column_stack([np.ones(len(x)), np.exp(-r * x)])
            return np.linalg.norm(y - a @ np.linalg.lstsq(a, y, rcond=None)[0])

        self.assertEqual(rates(x, y[None, :])[0], min(range(1, 901), key=error))
