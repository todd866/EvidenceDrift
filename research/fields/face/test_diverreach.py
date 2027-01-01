import unittest

import numpy as np

from diverreach import BASE, END, counts, sizes, update


class Exposure(unittest.TestCase):
    def test_explicit_weights(self):
        for p in (0.0, 0.02, 0.37, 0.98, 1.0):
            for q in (0.1, 0.5, 1.0):
                s = 0.05
                g = np.array([(1 - p) ** 2, 2 * p * (1 - p), p * p])
                w = g * (1 + np.arange(3) * q * s)
                self.assertAlmostEqual(update(p, q, s), (w[1] / 2 + w[2]) / sum(w))
                self.assertAlmostEqual(
                    update(p, q, s, True), q * update(p, 1, s) + (1 - q) * p
                )

    def test_equivalence(self):
        p = np.linspace(0, 1, 1001)
        np.testing.assert_allclose(
            update(p, 0.1, 0.05), update(p, 1, 0.005), rtol=1e-14
        )
        self.assertLess(update(0.37, 0.1, 0.05, True), update(0.37, 1, 0.005))

    def test_bins(self):
        self.assertEqual(
            counts(
                np.array([0.24, 0.515, 0.371, 0.12]),
                np.array([0.013, 0.188, 0.067, 0.067]),
            ),
            (3, 4, 3, 1),
        )

    def test_endpoints(self):
        self.assertEqual(sizes(0, 616), (BASE, BASE))
        self.assertEqual(sizes(616, 616), END)
