import unittest
import numpy as np
from torfawaz import lag, homogeneity, mix, D, calibrate, Y


class TestShells(unittest.TestCase):
    def test_activity(self):
        for old, young in [(30000, 20000), (41000, 41000), (40000, 0)]:
            f = mix(old, young)
            self.assertAlmostEqual(f + (1 - f) * np.exp(-old / D), np.exp(-young / D))

    def test_common_age(self):
        a, b, p = homogeneity(np.array([1.0, 3.0]), np.ones(2))
        self.assertAlmostEqual(a, 2.0)
        self.assertAlmostEqual(b, 2.0)
        self.assertAlmostEqual(p, 0.157299207)

    def test_collection(self):
        self.assertEqual(lag([(1, 4), (2, 5), (4, 6)]), 0)
        self.assertEqual(lag([(1, 4), (2, 5), (6, 9)]), 2)

    def test_reservoir(self):
        p = calibrate((Y, np.ones(len(Y))), 22000, 50, 500)
        self.assertAlmostEqual(p.sum(), 1)
        self.assertEqual(p.argmax(), 21500)
