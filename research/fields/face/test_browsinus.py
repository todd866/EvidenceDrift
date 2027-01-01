import os
import unittest
import numpy as np
from browsinus import curves, reconcile


class Compatibility(unittest.TestCase):
    def test_graph(self):
        x,c,a,b = curves(os.environ["DISSERTATION"])
        self.assertTrue(np.all(a>b))
        self.assertTrue(all(np.all(np.diff(v)>=0) for v in [a,b,c]))
        self.assertEqual(x[np.argmax(11*(a+b)-28*c)],2500)
        np.testing.assert_allclose([a[24],b[24],c[24]],[.83039,.49258,.46941],atol=.00001)
        d,(z,r,s,u) = reconcile([c,a,b])
        self.assertAlmostEqual(d,np.max(11*(a+b)-28*c)/50,places=7)
        np.testing.assert_allclose(28*z,11*r+11*s+6*u,atol=1e-8)
        for orig,v in zip([c,a,b],[z,r,s]):
            self.assertLessEqual(max(abs(orig-v)),d+1e-8)
        for v in [z,r,s,u]:
            self.assertTrue(np.all(np.diff(v)>=-1e-8))
            self.assertTrue(np.all((v>=0)&(v<=1)))

    def test_exact_mixture(self):
        a,b,u = np.array([[.2,.7],[.1,.5],[.1,.4]])
        self.assertAlmostEqual(reconcile([(11*(a+b)+6*u)/28,a,b])[0],0)

    def test_monotonicity_can_bind(self):
        # Both inferred missing risks valid separately, but in decreasing order.
        a = np.array([0.,.5])
        c = np.array([6.,11.])/28
        self.assertGreater(reconcile([c,a,a])[0],0)
