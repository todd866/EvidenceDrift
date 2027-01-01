import unittest
import numpy as np
from hubblind import folds,predict


class TestBlind(unittest.TestCase):
    def test_partition(self):
        points=np.array([[30,40],[30.1,40.5],[39,37],[40,35],[0,0]])
        for width in [5,10,15]:
            masks=list(folds(points,width,(.5,0)))
            np.testing.assert_array_equal(np.sum(masks,axis=0),np.ones(5))

    def test_no_leakage(self):
        rng=np.random.default_rng(92)
        geo=rng.normal(size=(20,2))
        age=np.arange(20)*1500
        c=rng.normal(size=(5,2))
        x=rng.random((5,20))
        test=age<6000
        y=x[2]+2*np.log1p(age/1000)
        a,p=predict(age,geo,y,c,x,x,test)
        np.testing.assert_array_equal(p,c[2])
        np.testing.assert_allclose(a[:,2],y[test])
        y[test]=1000
        b,q=predict(age,geo,y,c,x,x,test)
        np.testing.assert_array_equal(a,b)
        np.testing.assert_array_equal(p,q)
        raw=x.copy()
        raw[2,~test]=3000
        _,q=predict(age,geo,y,c,x,raw,test)
        self.assertFalse(np.array_equal(q,p))

    def test_weighted_fit_matches_repeated_rows(self):
        rng=np.random.default_rng(42)
        age=np.arange(12)*500
        geo=rng.normal(size=(12,2))
        c=rng.normal(size=(4,2))
        x=rng.random((4,12))
        y=x[0]+rng.normal(size=12)*.1
        w=np.arange(1,13)
        a,p=predict(age,geo,y,c,x,x,age==0,weights=w)
        j=np.repeat(np.arange(12),w)
        b,q=predict(age[j],geo[j],y[j],c,x[:,j],x[:,j],age[j]==0)
        np.testing.assert_array_equal(p,q)
        np.testing.assert_allclose(a,b)
