import unittest
import numpy as np
from scipy.integrate import quad
from neandwindow import compare, curves, tail, joint


class Window(unittest.TestCase):
    def test_integration(self):
        for age in [52, 97, 103.3, 110, 118, 121]:
            value = (
                quad(
                    lambda t: tail(t, age),
                    100,
                    120,
                    points=[age] if 100 < age < 120 else None,
                )[0]
                / 20
            )
            self.assertAlmostEqual(
                curves(age)[0], 0.05 * tail(200, age) + 0.005 * value, places=8
            )

    def test_no_contact(self):
        for age, share in [(121, 1), (110, 0)]:
            x = compare(age, 0, share=share)[1]
            np.testing.assert_allclose(x, 0.5)

    def test_aggregation(self):
        _, mixed, oracle = compare(110, 5, pulse=112)
        self.assertTrue(np.all(oracle >= mixed))
        both, mean, zero = joint(110, 5, 112)
        self.assertTrue(np.all(both >= mixed))
        self.assertTrue(np.all(zero >= np.exp(-mean)))

    def test_resolution(self):
        for date in [109, 112]:
            a = compare(110, 5, pulse=date)[1]
            b = compare(110, 5, pulse=date, step=0.01)[1]
            np.testing.assert_allclose(a, b, atol=0.00001)
