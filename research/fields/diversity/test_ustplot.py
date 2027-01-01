import unittest
import numpy as np
from ustplot import fit, spread


class TestClock(unittest.TestCase):
    def test_rates(self):
        x = np.linspace(0.0002, 0.1, 9981)
        for rates in ([91], [22, 209]):
            y = 300 + sum(20 * np.exp(-r * x) for r in rates)
            r, p = fit(x, y, len(rates))
            np.testing.assert_allclose(r, rates, rtol=1e-5)
            np.testing.assert_allclose(p(x), y)

    def test_spread(self):
        x = np.linspace(0.0002, 0.1, 9981)
        y = 5 + 3 * (1 + x * 220 / 0.7) ** (-0.7)
        r, p = spread(x, y)
        np.testing.assert_allclose(r, [220, 0.7], rtol=1e-5)
        np.testing.assert_allclose(p(x), y)
