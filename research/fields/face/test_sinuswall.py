from unittest import TestCase
from math import sqrt
from sinuswall import paired,threshold,bound

class Wall(TestCase):
    def setUp(self):
        self.wall=((3.5,1.09,3.04,.77),(3.70,1.27,3.27,.87))
    def test_paired(self):
        d,se,*_=paired(self.wall,1)
        self.assertAlmostEqual(d,.445)
        self.assertAlmostEqual(se,sqrt((1.18**2+.82**2)/30))
        self.assertAlmostEqual(paired(self.wall,threshold(self.wall))[-1],.05)
    def test_direction(self):
        for r in (0,.5,1):
            self.assertEqual(paired(self.wall,r),paired(self.wall[::-1],r))
    def test_scaling(self):
        x=(20.01,9.45,17.66,7.69)
        self.assertGreater(bound(self.wall[0],x,.005),.19)
        self.assertAlmostEqual(bound(x,x),0)
        self.assertLess(bound(self.wall[1],(22.24,8.13,18.02,6.72)),0)
        self.assertAlmostEqual(bound(self.wall[0],x),bound(self.wall[0],[10*a for a in x]))
