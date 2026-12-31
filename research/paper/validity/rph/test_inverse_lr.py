import unittest
from inverse_lr import feasible, solve, points
from calibration_final import key


class Inverse(unittest.TestCase):
    def test_direct(self):
        for n in range(3,15):
            for e in range(1,n-1):
                d=n-e
                for x,y in [(0,150),(100,100),(5,123),(200,50),(50,125),(67,133)]:
                    expected={(a,b) for a in range(e+1) for b in range(1,d)
                              if abs(200*a*d-2*x*e*b)<=e*b
                              and abs(200*(e-a)*d-2*y*e*(d-b))<=e*(d-b)}
                    self.assertEqual(expected,{(a,b) for a,l,h in feasible(n,x,y,e)
                                               for b in range(l,h+1)})

    def test_recovery(self):
        pair=((.72,.36,1.42),(1.17,.91,1.52))
        ts,rows=solve(pair,[22,108])
        self.assertEqual(ts,{22,108})
        self.assertEqual(rows,[(22,6,428)])
        with self.assertRaises(ValueError):
            points(((.721,),(1.17,)))

    def test_rounding(self):
        self.assertEqual(key({'N':16,'rows':[[1,6.3],[1,6.2],[2,12.5]]}),[2])
