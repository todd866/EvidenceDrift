from math import pi
from unittest import TestCase
from wallbudget import area,point,ref,evaluate,search

class Budget(TestCase):
    def test_baseline(self):
        for d in (10,20):
            self.assertEqual(point(d,3.4,0,2,4),ref(2,4))
    def test_masses(self):
        self.assertAlmostEqual(area(10,3.2,.32),80.064)
        self.assertAlmostEqual(area(20,2.5,.70),74.63)
    def test_mirror(self):
        a=evaluate(20,2.5,.7,3,6,shift=1)
        b=evaluate(20,2.5,.7,-3,6,shift=-1)
        for x,y in zip(a,b):
            self.assertAlmostEqual(x,y)
    def test_stability(self):
        a=point(20,2.5,.7,3,6)
        c,g,h,e,f=evaluate(20,2.5,.7,3,6)
        self.assertAlmostEqual(f*f*c,1)
        force=e/ref(0,4).bending*(ref(0,4).compliance/a.compliance)**.5
        self.assertAlmostEqual(force*a.reaction,pi**2*.7**3/(12*20.9**2))
    def test_nested(self):
        best=search(10,step=10)
        for (x,e),row in best.items():
            self.assertLessEqual(best[0,0][0],row[0])
            self.assertLessEqual(best[x,0][0],row[0])
