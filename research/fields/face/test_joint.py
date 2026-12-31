import unittest
import numpy as np
from joint import frame, entry, patches, ANGLES
from compliant import arrest


class Joint(unittest.TestCase):
    def test_axes(self):
        for p, y in ANGLES:
            q = frame(p, y)
            np.testing.assert_allclose(q.T @ q, np.eye(3), atol=1e-14)
            self.assertAlmostEqual(np.linalg.det(q), 1)
            self.assertEqual(np.sign(q[2, 1]), np.sign(p))
            self.assertEqual(np.sign(q[0, 1]), -np.sign(y))

    def test_tangent_and_miss(self):
        ray = np.array([[0, 3, 4, 6], [1, 1, 1, 1], [0, 0, 3, 0]])
        np.testing.assert_allclose(entry(ray, 0, 0, 5), [-4, -3, 1])

    def test_support(self):
        x = np.array([0, 0, 0, 22, 0])
        z = np.array([25, 0, -25, 25, 25])
        y = np.array([0, 0, 0, 0, 28])
        np.testing.assert_equal(
            patches(x, y, z, 0, 0, 0), [[1, 0, 0, 0, 0], [0, 0, 1, 0, 0]]
        )

    def test_independent_root(self):
        for gaps in [np.array([-2.0, 1.0, 3.0]), np.array([]), np.array([4.0, 4.0])]:
            for w in [25, 100, 400]:
                for b in [400, 1600, 6400]:
                    lo, hi = -5.0, 16.0
                    for _ in range(60):
                        t = (lo + hi) / 2
                        if (
                            np.maximum(0, t - gaps).dot(np.maximum(0, t - gaps))
                            + w * max(t, 0) ** 2
                            < b
                        ):
                            lo = t
                        else:
                            hi = t
                    self.assertAlmostEqual(arrest(gaps, 1, w, np.array([b]))[2][0], hi)
