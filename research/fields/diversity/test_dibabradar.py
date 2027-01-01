import unittest
import numpy as np
from dibabradar import common, residuals


class Radar(unittest.TestCase):
    def test_mask_and_coordinates(self):
        a = np.array([[1, 0, 1], [1, 1, -1]])
        b = np.array([[2, 2, 0], [2, 2, 2]])
        c = np.array([[3, 3, 3], [0, 3, 3]])
        xy, v = common([a, b, c], 100, 200)
        np.testing.assert_array_equal(xy, [[100, 200], [130, 170], [160, 170]])
        np.testing.assert_array_equal(residuals(v)[:, -1], [4, 4, 6])

    def test_common_reference(self):
        x = np.array([[3.0, 2, 1], [4, 1, 3], [-1, -1, 0], [-4, -3, -1]])
        for offset in [0, 2.3, -1.7]:
            v = residuals(x + [0, 0, offset])
            np.testing.assert_allclose(v[:, -1], offset)
            contrast = v[:2].mean(0) - v[2:].mean(0)
            self.assertAlmostEqual(contrast[2], contrast[3])
