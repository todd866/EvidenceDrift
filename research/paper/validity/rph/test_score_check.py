import unittest
from math import exp
from score_check import ticks,bound


class Checks(unittest.TestCase):
    def test_upper(self):
        for age in range(96):
            for f in [0,1]:
                eta=-3.0855+.02635*age+f*(-.5085+.0175*age)
                self.assertGreaterEqual(ticks(age,f),1000/(1+exp(-eta)))

    def test_floor(self):
        h={(g,f):[100,100]+[0]*19 for g in range(2) for f in range(2)}
        self.assertEqual(bound(h,0),0)
        h[0,0][2]=5
        self.assertEqual(bound(h,3),2*(1000-361))
        self.assertEqual(bound(h,6),0)
        with self.assertRaises(ValueError):
            bound(h,-1)
