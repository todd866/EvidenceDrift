from itertools import combinations
import unittest
from macaquepairs import residual, slope


class Pairs(unittest.TestCase):
    def test_normal_equations(self):
        for n in range(4,11):
            edges = list(combinations(range(n),2))
            r = residual(n,edges,[i*j for i,j in edges])
            for i in range(n):
                self.assertAlmostEqual(sum(x for e,x in zip(edges,r) if i in e),0)

    def test_known_slopes(self):
        ids = list(range(6))
        g = [[int(i+j in (4,6)) for j in ids] for i in ids]
        h = [[int(i+j==3) for j in ids] for i in ids]
        for a,want in [(g,1),(h,0),([[1-v for v in r] for r in g],-1)]:
            self.assertAlmostEqual(slope([g,h,a],ids,1,True),want)
            self.assertAlmostEqual(slope([g,h,a],ids[::-1],1,True),want)
