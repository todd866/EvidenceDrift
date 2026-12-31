import unittest
import numpy as np
from curvature import GRID, interpolate, row_control, cKDTree


class Curvature(unittest.TestCase):
    def test_control(self):
        w = np.array([[0.1, 0.4, 0.7, 1.0, 0.5], [1.0, 0.0, 0.0, 1.0, 0.0]])
        z = np.array([0, 2, 2, 0, 2])
        out = row_control(w, z)
        for k in (0, 2):
            np.testing.assert_allclose(out[:, z == k].sum(1), w[:, z == k].sum(1))
        np.testing.assert_allclose(out @ z, w @ z)
        np.testing.assert_allclose(row_control(out, z), out)

    def test_axis_and_mirroring(self):
        tree = cKDTree([[42, 2], [42, 68], [42, 6], [42, 64]])
        values = np.array([[0.0, 1.0], [0.2, 0.6], [0.6, 0.1], [0.8, 0.7]])
        ans = interpolate(tree, values, np.array([[4, 12], [8, 12]]), (30, 37, 1))
        np.testing.assert_allclose(ans, [[0.1, 0.7], [0.8, 0.4]])

    def test_grid(self):
        self.assertEqual(len(set(GRID)), 27)
        self.assertEqual(GRID[0], (30, 37, 1.2))
