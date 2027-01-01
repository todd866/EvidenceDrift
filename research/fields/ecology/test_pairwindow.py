from itertools import product
from math import prod
import unittest
import numpy as np
from pairwindow import outcomes,fisher,batch,pool,split_chance,schedule
from crosssearch import BASE,process


class Window(unittest.TestCase):
    def test_pool_by_enumeration(self):
        v=np.arange(1,18,dtype=float)
        v/=v.sum()
        expected=np.zeros(17)
        for group in product(range(17),repeat=3):
            idx=16 if 16 in group else 4*max(k//4 for k in group)+max(k%4 for k in group)
            expected[idx]+=prod(v[k] for k in group)
        np.testing.assert_allclose(pool(v),expected)

    def test_parallel(self):
        p=process(BASE*2,'independent')
        np.testing.assert_allclose(batch(p,1),p,atol=1e-14)
        q=batch(p,2)
        self.assertAlmostEqual(q[0,5],2*p[0,1]*p[0,4])
        self.assertEqual(q[0,8],0)
        v=list(schedule(p))
        self.assertAlmostEqual(v[0][2],np.linalg.matrix_power(batch(p,6),72)[0,16])
        self.assertAlmostEqual(v[-1][2],1-(1-np.linalg.matrix_power(q,72)[0,16])**3)

    def test_groups(self):
        self.assertAlmostEqual(fisher(12,0,7),2*792/346104)
        self.assertEqual(split_chance(1,.5),.75)
        self.assertEqual(outcomes(12,11,8,7),(0,4,1,7))
        with self.assertRaises(AssertionError):
            outcomes(12,11,8,6)
