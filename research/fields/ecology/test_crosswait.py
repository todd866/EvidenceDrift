from itertools import product
import unittest
from crosswait import rank,capped,runs,shifts


class Wait(unittest.TestCase):
    def test_pairs(self):
        a,b=[1,3,3,4],[1,1,2,6]
        win=sum((x<y)+.5*(x==y) for x,y in product(a,b))/16
        u,t,p,se=rank(a,b)
        self.assertEqual(t,2)
        self.assertEqual(p,win)
        self.assertEqual(u,16*(1-win))

    def test_integral(self):
        a,b=[2,2,9],[1,5,6]
        for lo,hi,s in runs(a,b):
            for t in range(lo,hi+1):
                d=capped(a,b,t)
                self.assertEqual(s,(d>0)-(d<0))

    def test_shift(self):
        a=[i%9 for i in range(120)]
        b=[v+17 for v in a]
        c,l,h=shifts(b,a)
        self.assertEqual(c,17)
        self.assertEqual(shifts(a,b),(-c,-h,-l))
        self.assertTrue(l<=17<=h)
