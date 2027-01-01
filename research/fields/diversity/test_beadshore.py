import unittest

import numpy as np

from beadshore import contrast, flags, km, norm


class Check(unittest.TestCase):
    def test_geo(self):
        p = np.array([[45, 0], [44, 0], [45, 1]])
        np.testing.assert_allclose(km(p, p[:1]), [0, 111.195, 78.626], atol=0.002)

    def test_ambiguity(self):
        self.assertEqual(norm("La Viña "), norm("La Vina"))
        self.assertEqual(flags("L. littorina, N. lapillus"), (False, True))
        self.assertEqual(flags("L. littorea, N. lapillus"), (True, True))

    def test_counts(self):
        self.assertEqual(contrast(2, 12), 1)
        self.assertEqual(contrast(1, 6), 1)
        self.assertEqual(contrast(124, 3), 248)

    def test_calendar(self):
        from beadtime import proximity

        p = np.array([0.5, 0, 0.5])
        q = np.array([0.1, 0.2, 0.7])
        for k in range(3):
            expected = sum(
                a * b
                for i, a in enumerate(p)
                for j, b in enumerate(q)
                if abs(i - j) <= k
            )
            self.assertAlmostEqual(proximity(p, q, k), expected)
