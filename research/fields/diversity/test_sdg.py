import unittest
from sdg import np, within, ordered

class Dates(unittest.TestCase):
    def test_order(self):
        x,y,z=np.array([[.2,.3,.5],[.5,.4,.1],[.3,.4,.3]])
        exact=np.array([sum(x[i]*y[j]*z[k] for i in range(3) for k in range(3)
                            if i>=j>=k) for j in range(3)])
        p,dist=ordered(x,y,z)
        self.assertAlmostEqual(p,exact.sum())
        np.testing.assert_allclose(dist,exact/p)

    def test_window(self):
        x,y=np.array([[.2,.3,.5],[.5,.4,.1]])
        for w in range(5):
            expected=sum(a*b for i,a in enumerate(x) for j,b in enumerate(y)
                         if abs(i-j)<=w)
            self.assertAlmostEqual(within(x,y,w),expected)
