import unittest
import numpy as np
from crossfit import forecasts, evaluate


class Paired(unittest.TestCase):
    def setUp(self):
        rng=np.random.default_rng(83)
        self.a=np.arange(80)%2
        self.x=rng.normal(size=(80,3))
        self.y=rng.integers(2,size=80)

    def test_exclusion(self):
        a,y,x=self.a,self.y,self.x
        p=forecasts(a,y,x,2000)
        for j in (0,23,57):
            v=y.copy()
            v[j]=-1
            np.testing.assert_array_equal(p[:,j],forecasts(a,v,x,2000)[:,j])

    def test_repeating_partition_adds_no_people(self):
        args=self.a,self.y,self.x
        for (k,u),(l,v) in zip(evaluate(*args,[1]),evaluate(*args,[1,1]),strict=True):
            self.assertEqual(k,l)
            np.testing.assert_allclose(u,v)
            if k.startswith('value'):
                self.assertEqual(u[1],u[2])
                self.assertEqual(u[3],u[4])

    def test_constant_features(self):
        d=dict(evaluate(self.a,self.y,np.zeros_like(self.x),[1,2]))
        np.testing.assert_allclose(d['loss means'],0,atol=1e-10)
        np.testing.assert_allclose(d['value add'],0)
        # A randomised tie differs from both constant actions.
        active=d['n,unknown,unstable,choose1'][3]
        zero=d['value zero'][0]
        one=d['value one'][0]
        self.assertEqual(active,(zero+80-one)/2)
        self.assertGreaterEqual(zero+one,80)
