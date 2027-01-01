import os
from pathlib import Path
import unittest
import numpy as np
from gulfmarket import network, best, grid


class Cost(unittest.TestCase):
    def test_exchange(self):
        z = grid(Path(os.environ['HUB_DIR']))
        ex, lat, lon, sea, ids, a, b = network(z,-65,.5,30,3)
        self.assertEqual(len(a), 12)
        self.assertEqual(len(set(zip(a,b))), 12)
        self.assertTrue(np.allclose(ex[np.arange(12), ids[a]], 0))
        self.assertTrue(np.allclose(ex[np.arange(12), ids[b]], 0))
        idx, v = best(ex, z>-65, np.ones(12))
        self.assertAlmostEqual(v,.0631,places=4)
        self.assertTrue(43 < lon.flat[idx] < 44)

    def test_price(self):
        costs = np.array([[.25, .1],[.05, .4]])
        self.assertEqual(best(costs,np.ones(2,bool),[1,1])[0],0)
        self.assertEqual(best(costs,np.ones(2,bool),[4,1])[0],1)
