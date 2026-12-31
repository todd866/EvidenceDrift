import unittest
from fractions import Fraction as Q
import numpy as np
from contests import choice, surplus
from footprint import margins


class Contests(unittest.TestCase):
    def test_choice_by_integration(self):
        for i in range(-5,26):
            x = Q(i,20)
            # Kinks coincide with endpoints of these midpoint bins.
            self.assertEqual(surplus(x), sum(max(0,x-Q(2*j+1,200)) for j in range(100))/100)

    def test_threshold(self):
        for i in range(151):
            d = choice(Q(1,2),Q(i,100))[2]
            self.assertEqual(d>0,i>50)
            self.assertEqual(d==0,i==50)

    def test_clearance(self):
        xyz = np.array([[0,1],[1,10],[0,0]],float)
        self.assertEqual(margins(xyz,np.array([4,0]),4,0,0),(-1,3))
        self.assertEqual(margins(xyz,np.array([4,0]),2,8,0),(-np.inf,-np.inf))
