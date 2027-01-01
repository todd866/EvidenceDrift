from unittest import TestCase
from wallbrace import solve,grid,ratios

class Wall(TestCase):
    def test_uniform(self):
        for L in (16,24,36):
            for shear in (False,True):
                t=3.4
                a=solve(L=L,w=0,width=L,shear=shear)
                self.assertAlmostEqual(a.compliance,L**3/(10*t**3)+shear*3.12*L/(12*t))
                self.assertAlmostEqual(a.bending,6*L/(8*t*t))
    def test_reflection(self):
        for lift in (False,True):
            a=solve(u=.75,x=.25,lift=lift)
            b=solve(u=.25,x=.75,lift=lift)
            for x,y in zip(a[:5],b[:5]):
                self.assertAlmostEqual(x,y)
            self.assertAlmostEqual(a.left,b.right)
    def test_grid(self):
        for (t,d,w,e,u,x,b),a,base in grid():
            self.assertAlmostEqual(24*t,24*a.thickness+w*(d+t-a.thickness))
            free=solve(24,t,d,w,e,u,x,b,lift=True)
            self.assertGreaterEqual(free.compliance+1e-10,a.compliance)
            self.assertGreaterEqual(min(free.left,free.right),-1e-10)
            for row in (free,a):
                self.assertAlmostEqual(row.left+row.right+row.reaction,1)
                self.assertAlmostEqual(row.right+u*row.reaction,x)
    def test_switch(self):
        a,b=solve(x=.25),solve(w=0,x=.25)
        c,f,*_=ratios(a,b)
        self.assertTrue(.944<f<.945 and .563<c<.564)
        self.assertGreater(ratios(a,b,2)[3],1)
        self.assertLess(ratios(a,b,4)[3],1)
        self.assertAlmostEqual(solve(x=.25,lift=True).reaction,.5)
