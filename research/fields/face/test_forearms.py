import unittest
from fractions import Fraction
from math import comb
from forearms import GROUPS, observed, pattern_counts, interaction, fisher


class TestForearms(unittest.TestCase):
    def test_bounds(self):
        self.assertEqual(list(map(observed,GROUPS)), [(14,17),(15,21)])
        self.assertEqual(set(pattern_counts(3,GROUPS[1][3])), {(1,0,3)})
        self.assertEqual(set(pattern_counts(4,GROUPS[0][3])), {(0,1,4),(0,2,3),(1,1,4)})

    def test_fisher(self):
        self.assertEqual(fisher(2,2,0,2), (Fraction(1,6),Fraction(1,3)))
        self.assertEqual(fisher(8,53,2,51)[1], fisher(2,51,8,53)[1])
        self.assertGreater(fisher(8,53,2,51)[0], Fraction(1,20))

    def test_condition(self):
        # Independent parameterisation assigns site within each bone type.
        w = interaction()
        v = {x: comb(30,x)*comb(429,53-x)*comb(12,10-x)*comb(515,41+x)
             for x in range(11)}
        for x in w:
            self.assertEqual(w[x]*v[8],v[x]*w[8])
