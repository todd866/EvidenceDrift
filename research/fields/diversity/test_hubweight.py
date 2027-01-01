import unittest
import numpy as np
from hubweight import split, weighted, centre


class CheckWeights(unittest.TestCase):
    def setUp(self):
        self.x = np.array([[3.0, 6, 5, 4, 0, 9], [2.0, 1, 3, 7, 5, 4]])
        self.y = np.array([5.0, 7, 2, 1, 6, 9])
        self.w = np.array([1, 4, 2, 2, 1, 5])
        self.m = np.arange(6) > 2

    def test_replication(self):
        rows = np.repeat(np.arange(6), self.w)
        expected = np.corrcoef(np.vstack([self.x, self.y])[:, rows])[:2, 2]
        np.testing.assert_allclose(
            weighted(self.x, self.y, self.w[None, :])[0], expected
        )

    def test_omit(self):
        for i, row in enumerate(weighted(self.x, self.y, self.w * (1 - np.eye(6)))):
            keep = np.arange(6) != i
            expected = np.cov(
                np.vstack([self.x, self.y])[:, keep], fweights=self.w[keep]
            )
            np.testing.assert_allclose(
                row,
                expected[:2, 2] / np.sqrt(expected.diagonal()[:2] * expected[2, 2]),
                atol=1e-12,
            )

    def test_decompose(self):
        v = split(self.x, self.y, self.w, self.m)
        self.assertAlmostEqual(sum(v[:3]), v[-1])
        a, b = weighted(self.x, self.y, self.w[None, :])[0]
        self.assertAlmostEqual(a - b, v[-1])
        for z in [self.x, self.y]:
            centred = centre(z, self.w, self.m)
            for k in [self.m, ~self.m]:
                np.testing.assert_allclose(centred[..., k] @ self.w[k], 0, atol=1e-12)
