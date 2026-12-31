import unittest
import numpy as np
from frontal import design, predict, contrast, PAIRS


class Checks(unittest.TestCase):
    def test_table(self):
        self.assertEqual(
            [contrast(*p) for p in PAIRS],
            [(35, -115, -43, -80, -8), (54, -177, -56, -123, -2)],
        )

    def test_holdout(self):
        x = np.random.default_rng(42).normal(size=(40, 17))
        tr = np.arange(40) < 30
        y = x[:, [0, 1]].copy()
        p = predict(x, y, tr)
        np.testing.assert_allclose(p[2], y[~tr], atol=1e-10)
        y[~tr] += 500
        np.testing.assert_allclose(p, predict(x, y, tr))
        size, three, z = design(x, tr)
        np.testing.assert_allclose(three[:, 1:] + size, z[:, [14, 16]], atol=1e-12)
        np.testing.assert_allclose(z[tr].mean(0), 0, atol=1e-12)
