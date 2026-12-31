from fractions import Fraction
from itertools import combinations
import unittest

from inlandfish import retained, rounding


class Fish(unittest.TestCase):
    def test_overlap(self):
        for n in range(1, 9):
            for a in range(n+1):
                for b in range(n+1):
                    left = set(range(a))
                    counts = {n-len(left.union(x)) for x in combinations(range(n), b)}
                    self.assertEqual(counts, set(retained(n, a, b)))

    def test_rounding(self):
        for n in (487, 491):
            self.assertEqual(rounding(n), [k for k in range(n+1)
                             if round(Fraction(1000*k, n)) == 631])

    def test_cutoff(self):
        shares = [Fraction(k+c, 15+b+c) for b in (94,95) for c in range(19,38)
                  for k in range(b+1)]
        self.assertEqual((min(shares), max(shares)), (Fraction(19,129), Fraction(132,147)))
