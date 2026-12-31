import unittest
from itertools import product
import numpy as np
from plane import interval, margin


class Contact(unittest.TestCase):
    def test_cube(self):
        points = np.array(list(product((-2, 2), repeat=3)), float)
        gap, _ = margin(points, np.array([[0.4, 0.8, -1.25], [0, 0, 0]]))
        self.assertAlmostEqual(gap, 0.75)

    def test_interior_without_vertex_hit(self):
        tri = np.array([[[-4.0, 0, -4], [4.0, 0, -4], [0.0, 0, 4]]])
        for x in (0.0, 0.37):
            lo, hi = interval(tri, x, 0.0, 1.0)
            self.assertLessEqual(lo, -1.0)
            self.assertGreaterEqual(hi, -1.0)

    def test_edge(self):
        tri = np.array([[[0.0, 0, -4], [4.0, 0, -4], [0.0, 0, 4]]])
        lo, hi = interval(tri, -0.6, 0.0, 1.0)
        self.assertLessEqual(lo, -0.8)
        self.assertGreaterEqual(hi, -0.8)
