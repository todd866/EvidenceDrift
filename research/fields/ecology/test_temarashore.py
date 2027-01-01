from itertools import combinations
import unittest
import numpy as np
from temarashore import cover,paths,ocean


class Shore(unittest.TestCase):
    def test_cover(self):
        for bits in range(512):
            hits = np.array([bool(bits&(1<<i)) for i in range(9)]).reshape(3,3)
            brute = next((k for k in range(1,4) for cols in combinations(range(3),k)
                          if hits[:,cols].any(1).all()),None)
            self.assertEqual(cover(hits),brute)

    def test_corner_and_metric(self):
        land = np.ones((3,3),bool)
        d,_ = paths(land,[3,4],[[0,0]])
        self.assertAlmostEqual(d[0,2,2],10)
        land[0,1] = land[1,0] = False
        d,_ = paths(land,[3,4],[[0,0]])
        self.assertTrue(np.isinf(d[0,2,2]))

    def test_isolated_depression(self):
        z = np.eye(3)*-1
        self.assertEqual(ocean(z,-.5).sum(),1)
