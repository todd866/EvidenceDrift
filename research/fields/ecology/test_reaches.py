import os
import unittest

import numpy as np

from reaches import distance, route, walk


class Check(unittest.TestCase):
    def flow(self, z):
        return route(os.environ["DRAINAGE"], z, np.ones_like(z))

    def test_open_edges(self):
        for z in [
            np.ones((8, 13)),
            np.random.default_rng(42).integers(0, 40, (20, 15)).astype(float),
        ]:
            a = self.flow(z)
            self.assertEqual(a.sum() - a[1:-1, 1:-1].sum(), z.size)
            self.assertTrue((a >= 1).all())

    def test_basin(self):
        z = np.full((7, 7), 10.0)
        z[1:-1, 1:-1] = 0
        z[0, 3] = 2
        self.assertEqual(self.flow(z)[0, 3], 26)

    def test_steepest(self):
        z = np.array([[10, 1, 10], [1, 5, 10], [10, 10, 10]], float)
        self.assertEqual(self.flow(z)[1, 0], 2)

    def test_barrier(self):
        land = np.ones((7, 7), bool)
        land[:-1, 3] = False
        src = np.zeros_like(land)
        src[0, 1] = True
        w = walk(land, src, 1, 20)
        self.assertGreater(w[0, 5], 15)
        self.assertTrue(np.all(distance(src, 1)[land] <= w[land] + 1e-8))
        self.assertTrue(np.isinf(w[0, 3]))
        self.assertTrue(np.isinf(walk(land, src, 1, 5)[0, 5]))

    def test_wet_target(self):
        wet = np.zeros((4, 4), bool)
        wet[0] = True
        d = walk(~wet, wet, 1, 2.1)
        self.assertTrue(np.all(d[2] == 2))
        self.assertTrue(np.isinf(d[3]).all())
