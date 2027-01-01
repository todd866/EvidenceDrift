from itertools import product
import unittest
import numpy as np
from shorechoice import masks, floor, weights


class Choices(unittest.TestCase):
    def test_gap(self):
        for bits in product([False,True],repeat=4):
            near,base,extra = masks(np.where(np.array(bits)[:,None],5,6))
            idx = np.flatnonzero(bits)
            gap = bool(len(idx) and idx[-1]-idx[0]+1>len(idx))
            chain = base|extra[2]
            full = near & (near.sum(0)>=2)
            self.assertEqual(gap,bool((extra & ~extra[2]).any()))
            self.assertEqual(not gap,np.array_equal(chain,full))

    def test_bounds(self):
        for diff in product([-1,0,1],repeat=4):
            for r in (1,2,4):
                ref = min(np.dot(diff,w)/sum(w) for w in product([1,r],repeat=4))
                self.assertAlmostEqual(ref,floor(np.array([diff]),np.ones((1,4)),r))

    def test_walk(self):
        d = np.array([[1.,2.,np.inf]])
        for rate,x in [(0,.5),(1,2/3)]:
            np.testing.assert_allclose(weights(d,d<=5,rate),[[x,1-x,0]])

    def test_unequal(self):
        d = np.array([4.954,4.767,4.245,7.003])[:,None]
        for b,loss in [(4,True),(5,False)]:
            _,_,x = masks(d,np.array([5,b,5,5])[:,None])
            self.assertEqual(loss,bool((x & ~x[2]).any()))
