import unittest
from itertools import product
from dalma import np, span, any_context, lag


class Tests(unittest.TestCase):
    def test_exact(self):
        p = np.array([[.2,.3,.5],[.4,.1,.5],[.3,.3,.4],[.6,.1,.3]])
        for r in range(3):
            one = both = 0.
            for i,j,k,l in product(range(3),repeat=4):
                mass = np.prod(p[np.arange(4),[i,j,k,l]])
                a = max(i,j,k)-min(i,j,k)<=r
                b = max(i,j,l)-min(i,j,l)<=r
                one += mass*a
                both += mass*(a or b)
            self.assertAlmostEqual(span(p[:3],r),one)
            self.assertAlmostEqual(any_context(*p[:2],p[2:],r),both)

    def test_identical_dates(self):
        p = np.array([[0,1,0]]*3)
        self.assertEqual(span(p,0),1)

    def test_direction(self):
        x,y = lag(np.array([0,0,1]),np.array([1,0,0]))
        self.assertEqual(x[y.argmax()],2)
