import unittest
from fractions import Fraction
from selection import Arm,bounds
from star_age import reconstruct,interaction,matches


class Age(unittest.TestCase):
    def test_recovery(self):
        old,young = reconstruct()
        self.assertEqual(old, ((Arm(151,122,62),62),(Arm(154,145,54),55)))
        self.assertEqual(young, ((Arm(179,152,75),76),(Arm(177,168,89),89)))
        self.assertTrue(matches(1,16,63))
        self.assertFalse(matches(1,16,62))

    def test_fragility(self):
        a,b = [a for a,y in reconstruct()[0]]
        self.assertEqual(next(bounds(a,b))[1], Fraction(35,17429))
        self.assertEqual(next(bounds(a,Arm(154,145,55)))[1], Fraction(-116,17429))

    def test_interaction(self):
        self.assertLess(interaction(reconstruct(),False)[1],.05)
        self.assertGreater(interaction(reconstruct(),True)[1],.05)
