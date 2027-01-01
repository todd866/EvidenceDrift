import os
from pathlib import Path
import unittest
import numpy as np
from archaiclink import extract,contrast,minimum,excess,sorting


class Contrast(unittest.TestCase):
    def test_bound(self):
        for q in (.1,.5,.75,.9):
            for within_a,within_b in [(0,1),(.2,.8),(.1,.98)]:
                A,B = q*within_a+1-q,q+(1-q)*within_b
                if A>=B:
                    continue
                L,H = .5*(A+B),.97*A+.03*B
                bound = minimum(.5,.97,L,H)
                self.assertLessEqual(bound,q+1e-12)
                if (within_a,within_b)==(0,1):
                    self.assertAlmostEqual(bound,q)
                self.assertAlmostEqual(excess(.5,.97,L,H,bound),0)

    def test_panel(self):
        panels = list(extract(Path(os.environ['COBRAA_DIR'])))
        for (x,y,c),n in zip(panels,(1570,1572),strict=True):
            self.assertEqual(len(x),n)
            self.assertEqual(len(set(c)),7)
            self.assertAlmostEqual(x.min(),.4171,places=4)
            a,b,L,H = contrast(x,y)
            # Solve independently for the response at A=0 and A=1.
            B,A = np.linalg.solve([[1-a,a],[1-b,b]],[L,H])
            self.assertAlmostEqual(1-A/B,minimum(a,b,L,H))

    def test_null(self):
        h,d,fresh = sorting(0)
        self.assertAlmostEqual(d[0]-d[1],(h[0]-h[1])/2,delta=.06)
        self.assertLess(abs(fresh[0]-fresh[1]),.06)
        self.assertGreater(np.subtract(*sorting(.3)[1]),8)
