import unittest
import numpy as np
from pitch import rotate, offset, poses
from recoil import paths


class Pose(unittest.TestCase):
    def test_inverse(self):
        y, z = np.array([9.0, 0.0, -4.0]), np.array([3.0, 1.0, 0.0])
        for a in (-12, 0, 12):
            u, v = rotate(y, z, a)
            np.testing.assert_allclose(u * u + v * v, y * y + z * z)
            np.testing.assert_allclose(rotate(u, v, -a), (y, z), atol=1e-12)

    def test_sign(self):
        self.assertAlmostEqual(offset(0), -12)
        self.assertGreater(offset(-12), 0)
        self.assertLess(offset(12), -12)

    def test_frontal(self):
        x, z = np.meshgrid(np.arange(-28, 29, 3.0), np.arange(-28, 29, 3.0))
        x, z = x.ravel(), z.ravel()
        sides = [((sign * x, 5 + z / 20, z), None) for sign in (-1, 1)]
        for (pair, height), new in zip(
            paths(sides, 9), poses(sides, 9, 0), strict=True
        ):
            for g, (actual, h) in zip(pair, new, strict=True):
                np.testing.assert_allclose(actual, g, atol=1e-12)
                np.testing.assert_array_equal(height, h)
