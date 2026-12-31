import unittest
from itertools import product
from observed import projection,witness


class Projection(unittest.TestCase):
    def test_exhaustive(self):
        for strata in [[(6,4,4),(7,2,6),(5,1,3)],[(4,2,0),(3,1,3)]]:
            for total in range(10):
                ok=[v for v in product(*(range(h+1) for n,h,u in strata))
                    if sum(v)==total and all(0<=u-x<=n-h for x,(n,h,u) in zip(v,strata))]
                if not ok:
                    with self.assertRaises(ValueError):
                        projection(strata,total)
                    continue
                count,r=projection(strata,total)
                self.assertEqual(count,len(ok))
                self.assertEqual(r,[(min(z),max(z)) for z in zip(*ok)])
                if count>1:
                    self.assertNotEqual(witness(strata,total,ok[0]),list(ok[0]))

    def test_malawi(self):
        self.assertEqual(projection([(40,17,21),(125,13,30),(584,91,118)],39),
                         (252,[(0,17),(0,13),(9,39)]))

    def test_weighting(self):
        from observed_weight import weights
        import numpy as np
        self.assertTrue(np.allclose(weights(np.array([2.,-1.]),np.array([10,2])),[1/12,-.15]))

    def test_bounded_compositions_independent(self):
        from math import comb
        # Coefficient of degree 272-37 in the product of four finite series.
        widths=[134,115,83,197]
        count=0
        for mask in product([0,1],repeat=4):
            k=272-37-sum(i*w for i,w in zip(mask,widths))
            if k>=0:
                count+=(-1)**sum(mask)*comb(k+3,3)
        self.assertEqual(count,1125776)
        self.assertEqual(projection([(530,170,397),(356,114,192),(305,82,158),
                                     (743,196,428)],272)[0],count)
