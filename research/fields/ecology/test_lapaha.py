from fractions import Fraction as F
import os
import unittest
from lapaha import counts, workshops, expected, scale, allocations


class Checks(unittest.TestCase):
    def test_reweight(self):
        early, late = counts(os.environ["C"])
        k = scale(early,late)
        self.assertEqual(k,24)
        self.assertEqual(expected(early,44,k),(24,6,14))
        self.assertEqual(expected(early,42,1),early)
        self.assertEqual(expected((2*4,12,28),44,6),expected(early,44,k))

    def test_surface(self):
        scenarios = list(allocations(7))
        self.assertEqual(len(set(scenarios)),36)
        self.assertTrue(all(sum(s)==7 for s in scenarios))
        self.assertEqual(min(scale((2+i,12+j,28+k),(24,5,15))
                             for i,j,k in scenarios),F(16,3))

    def test_production(self):
        p,t,s = workshops(os.environ["W"])
        self.assertEqual(s,t)
        self.assertEqual(sum(p),9)
        self.assertEqual([i for i,v in enumerate(s,1) if v],[4,5,9,13,14])
        self.assertTrue(all(a>=b for a,b in zip(p,s)))
