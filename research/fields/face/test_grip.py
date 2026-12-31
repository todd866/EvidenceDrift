import unittest
from grip import bounds, simulate, contrast


class TwinCheck(unittest.TestCase):
    def test_histories(self):
        for r in [.27,.28]:
            for c in [0,r/2,r]:
                values = simulate(r,.5,.8,c)
                for x,y in zip(values,[r,.5,.8,c,contrast(r,.5,.8,c)],strict=True):
                    self.assertAlmostEqual(x,y)
            with self.assertRaises(ValueError):
                simulate(r,.7,.8,0)

    def test_matrix(self):
        # Independent check by all four eigenvalues of the covariance matrix.
        for r in [.27,.28,.8]:
            for t in [.3,.5,.7]:
                for s in [.65,.8,.94]:
                    lo,hi = bounds(r,t,s)
                    for i in range(-100,101):
                        c = i/100
                        valid = all(2+k*(t+s) >= ((t-s)**2+4*(r+k*c)**2)**.5-1e-10
                                    for k in [-1,1])
                        self.assertEqual(valid,lo-1e-10<=c<=hi+1e-10)
