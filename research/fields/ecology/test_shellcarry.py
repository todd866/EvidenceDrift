from itertools import product
from unittest import TestCase
from shellcarry import REBUILT, HOME, FOLLOW, ALL, breadth, extremes, F, distance


class Carry(TestCase):
    def test_table(self):
        self.assertEqual([sum(HOME),sum(FOLLOW)-31788,sum(ALL)],[15100,4,142750])
        self.assertEqual(sum(x*x for x in FOLLOW),293830144)
        self.assertEqual([i for i,(x,y) in enumerate(zip(HOME,REBUILT))
                          if abs(x-y)>5],[2])
        self.assertEqual(REBUILT[2],F(29329,10))
        self.assertGreater(breadth(REBUILT),breadth(FOLLOW))
        self.assertEqual(distance(HOME,FOLLOW),
                         sum(max(0,F(x,sum(HOME))-F(y,sum(FOLLOW)))
                             for x,y in zip(HOME,FOLLOW)))

    def test_grid(self):
        for row in ((0,3,7),(4,5,12),(1,3,5,9)):
            lo,hi = extremes(row,25)
            grid = [breadth(z) for z in product(*[range(3*x,5*x+1) for x in row])]
            self.assertEqual(min(grid),lo)
            self.assertLessEqual(max(grid),hi)
            self.assertLess(hi-max(grid),F(1,100))

    def test_envelope(self):
        for row in (HOME,FOLLOW):
            for pct in (10,15,20,25,30,35):
                lo,hi = extremes(row,pct)
                # Independent check of maximum via fixed point bisection.
                a,b = 0,max(row)*2
                for _ in range(80):
                    t = (a+b)/2
                    z = [min(x*(1+pct/100),max(t,x*(1-pct/100))) for x in row]
                    if sum(x*(x-t) for x in z)>0:
                        a = t
                    else:
                        b = t
                self.assertAlmostEqual(float(hi),sum(z)**2/sum(x*x for x in z))
                self.assertLessEqual(lo,breadth(row))
        self.assertGreater(extremes(HOME,30)[0],extremes(FOLLOW,30)[1])
        self.assertLess(extremes(HOME,35)[0],extremes(FOLLOW,35)[1])
