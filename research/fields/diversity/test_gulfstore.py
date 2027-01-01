import unittest
import numpy as np
from gulflearn import X, SPEED, SIZES, N, SHAPE, hits
from gulfstore import rates, ages


class Store(unittest.TestCase):
    def test_baseline(self):
        self.assertAlmostEqual(rates(0)[1],.2754891,places=7)
        self.assertAlmostEqual(rates(7)[1],1.)
        np.testing.assert_array_equal(np.bincount(ages().max(axis=0).ravel()),
                                     [24,116,280,273,275,121,121,121])

    def test_boundaries(self):
        for lag in range(8):
            for width in [1,3,11,110]:
                share=sum((t-lag)//width==t//width for t in range(width))/width
                self.assertAlmostEqual(share,max(0,1-lag/width))

    def test_full_space(self):
        # Direct 4D chain. Look for an opening in each trailing window.
        lag=np.full(N,11)
        for t in range(11):
            ready=np.zeros_like(X,dtype=bool)
            for d in range(3):
                ready |= (X+(t-d)*SPEED)%11 < SIZES
                ok=((X[:,0]+t)%11==0)&ready.all(axis=1)
                lag[ok]=np.minimum(lag[ok],d)
        self.assertTrue(np.array_equal(lag==0,hits().ravel()>0))
        success=np.where(lag<=2,.9**lag,0.).reshape(SHAPE)
        p=np.full(SHAPE,1./N)
        for _ in range(1200):
            q=p*(1-success)/8
            p=.02/N+.98*(p*success+sum(np.roll(q,s,j) for j in range(4) for s in [-1,1]))
        self.assertAlmostEqual((p*success).sum(),rates(2,.1)[1],places=9)
