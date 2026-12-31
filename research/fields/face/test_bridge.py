import unittest
import numpy as np
from bridge import distance, fit, limits, gap


class Bridge(unittest.TestCase):
    def test_triangle(self):
        x = np.array([[0.,0.],[1.,0.],[0.,1.]])
        self.assertAlmostEqual(distance(x,np.array([1.,1.])),0.5)
        self.assertAlmostEqual(distance(x,np.array([.3,.5])),0.)
        # Unique matching point at tolerance 0.5.
        y = np.array([4.,1.,3.])
        np.testing.assert_allclose(limits(x,y,np.ones(2),0.5),[2.,2.])
        np.testing.assert_allclose(limits(x,y,np.ones(2),1.),[1.,4.])

    def test_range(self):
        x = np.array([[1.],[2.],[2.],[3.]])
        y = np.array([2.,1.,6.,4.])
        np.testing.assert_allclose(limits(x,y,np.array([2.]),0),[1.,6.])
        np.testing.assert_allclose(limits(x,y,np.array([1.]),0),[2.,2.])

    def test_fit(self):
        x = np.arange(10.).reshape(-1,1)
        z = np.array([13.]*3+[8.]*4).reshape(-1,1)
        np.testing.assert_allclose(gap(fit(x,np.c_[2*x+1,-x],z)),[10.,-5.])
