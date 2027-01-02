import os
import unittest
from caretiming import *


class Care(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g,cls.w = read(os.environ['CARE_XML'])

    def test_extract(self):
        self.assertEqual(self.g,[[F(n,100) for n in r] for r in
            ((6,29,81,57,54),(-6,49,63,72,41),(6,21,26,26,31))])
        self.assertEqual(self.w[2],[F('.235'),F('.25')])

    def test_exact(self):
        for change,n in ((False,357),(True,423)):
            e,k,p = certificate(self.g,change)
            self.assertEqual(e,F(n,3700))
            for i,r in enumerate(p):
                for j,v in enumerate(r):
                    self.assertEqual(v,p[0][j]*k[i])
                    self.assertLessEqual(abs(v-self.g[i][j+1]+change*self.g[i][0]),e)

    def test_all_minors(self):
        # Check all pairwise row/time rectangles independently.
        from itertools import combinations
        for change in (False,True):
            x = [[v-change*r[0] for v in r[1:]] for r in self.g]
            lower = []
            for r,s in combinations(x,2):
                for i,j in combinations(range(4),2):
                    a,b,c,d = r[i],s[i],r[j],s[j]
                    lower.append(abs(a*d-b*c)/(a+b+c+d))
            self.assertEqual(max(lower),certificate(self.g,change)[0])

    def test_sensitivity(self):
        self.assertLess(sensitivity(self.w,0),.55)
        self.assertGreater(sensitivity(self.w,-1),.55)
