from itertools import product
from unittest import TestCase
import numpy as np
from transport import bounds,horizon,run,halves,stability


class Transport(TestCase):
    def test_time(self):
        self.assertEqual([horizon(t,e,90) for t in (89,90,91) for e in (0,1)],
                         [-1,0,1,0,1,1])

    def test_bounds(self):
        y=np.array([-1,0,-1,1,-1])
        score=lambda v:(v-np.array([.9,.8,.3,.2,.5]))**2-(v-.4)**2
        x=[score(np.array([i,0,j,1,k])).mean() for i,j,k in product((0,1),repeat=3)]
        np.testing.assert_allclose(bounds(y,score),(min(x),max(x)))

    def test_missing(self):
        a=np.repeat([0,1],100)
        rng=np.random.default_rng(44)
        X=rng.normal(size=(200,4))
        y=rng.integers(2,size=200)
        y[~halves(a,1620)]=-1
        for _,l,h,v,w,_,_ in run((a,y,X),1620):
            self.assertLessEqual(l,h)
            self.assertLessEqual(v,w)
        self.assertEqual(stability(np.array([[1,0,0,-1,1],[0,0,0,0,0]])),(0,1,0,1))
