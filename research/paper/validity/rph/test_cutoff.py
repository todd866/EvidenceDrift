from fractions import Fraction
from itertools import product
from unittest import TestCase
from cutoff import interval,retained,threshold


class Cutoff(TestCase):
    def test_all_subsets(self):
        for n in range(1,9):
            for y in range(n+1):
                possible=[set() for _ in range(n)]
                for bits in product((0,1),repeat=n):
                    k=sum(bits)
                    if k<n:
                        possible[k].add(Fraction(y-sum(bits[:y]),n-k))
                for k,v in enumerate(possible):
                    self.assertEqual(retained(n,y,k),(min(v),max(v)))

    def test_scope(self):
        self.assertEqual(threshold((151,62),(154,55)),9)
        self.assertEqual(threshold((122,62),(145,54)),18)
        self.assertEqual(interval((151,62),(154,55),25,25),
                         (Fraction(37,126)-Fraction(55,129),Fraction(62,126)-Fraction(30,129)))
        self.assertIsNone(threshold((4,4),(5,0)))
        with self.assertRaises(ValueError):
            retained(5,3,5)
