import unittest

import numpy as np

from atlas import surface


class Projection(unittest.TestCase):
    def test_sloped_square_over_back_layer(self):
        points = np.array([[0, 1, 0], [2, 5, 0], [2, 3, 2], [0, -1, 2]], float)
        for faces in ([[0, 1, 2], [2, 3, 0]], [[1, 2, 3], [3, 0, 1]]):
            top = points[faces]
            edge = np.array([[[0, -20, 0], [0, -30, 0], [0, -40, 1]]])
            x, y, z = surface(np.concatenate([top + [0, 6, 0], edge, top]), 0.5)
            self.assertEqual(len(y), 25)
            np.testing.assert_allclose(y, 1 + 2 * x - z)
