import unittest
import numpy as np
from islandcut import cut, check


class Test(unittest.TestCase):
    def test_saddle(self):
        z = np.full((7, 7), -40.0)
        z[3, 1:6] = [2, -15, -15, -15, 2]
        z[2, 1:6] = [-8, -9, -10, -9, -8]
        self.assertEqual(cut(z, [(3, 1), (3, 5)], 1), (-1001, -1000))

    def test_diagonal(self):
        z = np.eye(5)
        for conn in [1, 2]:
            self.assertEqual(check(z, [(1, 1), (3, 3)], 0.5, conn)[0], (conn == 2,))

    def test_basin(self):
        z = np.ones((5, 5))
        z[2, 2] = -1
        self.assertFalse(check(z, [(1, 1), (2, 2)], 0, 1)[0][0])
        self.assertTrue(check(z, [(1, 1), (2, 2)], 0, 1, True)[0][0])
