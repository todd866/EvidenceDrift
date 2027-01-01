from itertools import product
from math import log
import unittest
from boatmutual import fixed, scores, witness, N, M, S


class TestSharing(unittest.TestCase):
    def test_exact_model(self):
        for z,s,m in product(range(1,9),repeat=3):
            d,t = z+s+m,s+2*m
            u,v = log(s/(2*z)),log(4*m*z/s**2)
            for x,y in zip(scores(d,t,m)[1:],fixed(d,t,m,u,v)):
                self.assertAlmostEqual(x,y)

    def test_extreme_graphs(self):
        for n,o,i in [(25,549,343),(36,539,398),(19,331,236),(13,317,222),(32,387,414)]:
            for common in (0,min(o,i)):
                (a,b,c),(r,s) = witness(n,o,i,common)
                self.assertEqual((a+b,a+c,a+r,b+c+s),(o,i,M,S))
                self.assertLessEqual(a+b+c,n*(N-n))

    def test_small_graphs(self):
        pairs = [(i,j) for i in range(4) for j in range(4) if i!=j]
        for bits in product(range(2),repeat=len(pairs)):
            g = {e for e,b in zip(pairs,bits) if b}
            out = sum(i<2 for i,j in g)
            inc = sum(j<2 for i,j in g)
            single = sum(i<2<=j and (j,i) not in g for i,j in g)
            self.assertGreaterEqual(single,out-inc)
