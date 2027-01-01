from math import exp
import random
import unittest
from boatledger import ROWS, N, baseline, caps, refit, moment


class Ledger(unittest.TestCase):
    def test_information(self):
        for row,expected in zip(ROWS.values(),[27369,27626,27617,27449,27681],strict=True):
            n,a,g,r = row[:4]
            out,inc,_ = baseline(n,a,g,r)
            self.assertEqual(round(refit(n,out[0],inc[0])[-1]),expected)

    def test_moment(self):
        rng = random.Random(5)
        for k in (1,13,25,317):
            for t in (.074,.15,.185):
                for values in ([2.98]*N,[16]+[2.93]*(N-1),
                               sorted([rng.uniform(1.7,4.1) for _ in range(N)],reverse=True)):
                    self.assertLessEqual(sum(exp(t*x) for x in values[:k]),moment(k,t,.815))

    def test_full_dyads(self):
        for n,_,_,_,a,g,r,b,c,m in ROWS.values():
            shares = [4 if i<100 else 2.5 for i in range(N)]
            for g,r in [(g,r),(-g,r),(g,-r)]:
                out = inc = 0
                for i in range(n):
                    for j in range(N):
                        if i==j:
                            continue
                        x = exp(a+g+r*(j<n)+b*shares[i]+c*shares[j])
                        y = exp(a+r+g*(j<n)+c*shares[i]+b*shares[j])
                        z = x*y*exp(m)
                        out += (x+z)/(1+x+y+z)
                        inc += (y+z)/(1+x+y+z)
                for actual,cap in zip((out,inc,out-inc),caps(n,a,g,r,b,c,m)):
                    self.assertLess(actual,cap)
