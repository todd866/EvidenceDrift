from fractions import Fraction
from itertools import product
from math import comb
from unittest import TestCase
from toolview import denominators, fisher, outcomes, rounded


class ToolView(TestCase):
    def test_rounding(self):
        self.assertTrue(rounded(39,48,813))
        self.assertFalse(rounded(39,48,812))
        for stage,expected in enumerate([(123,133),(130,140),(130,141)]):
            pairs = {(sum(n for n,d in row),sum(d for n,d in row)) for row in denominators(stage)}
            self.assertEqual(pairs,{expected})
        self.assertEqual({row[2] for row in denominators(1)},{(48,48)})

    def test_ranges(self):
        for bars,n,k in [((41,62,18,61),123,84),((36,65,31,65),130,70),((45,64,19,66),130,92)]:
            for w in range(3):
                self.assertEqual(set(outcomes(bars,n,w)),set(range(k-3*w,k+3*w+1)))

    def test_equal_rows(self):
        # With equal row totals the two tails are symmetric.
        for x,y in product(range(25),repeat=2):
            s = x+y
            tail = sum(comb(24,i)*comb(24,s-i) for i in range(min(x,y)+1))
            p = min(Fraction(1),Fraction(2*tail,comb(48,s)))
            self.assertEqual(fisher(x,24-x,y,24-y),p)
            self.assertFalse(rounded(p.numerator,p.denominator,84))
