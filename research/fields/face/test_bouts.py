import itertools
import unittest
from fractions import Fraction
from bouts import schedule, measures, mean, audit


class TestBouts(unittest.TestCase):
    def test_pin(self):
        with self.assertRaises(ValueError):
            audit(b'changed')

    def test_streak(self):
        self.assertEqual(measures(*schedule([1]*8, 'winner')), (9,8,8,28,0,0))
        self.assertEqual(measures(*schedule([1]*8, 'loser')), (9,8,1,28,28,0))

    def test_every_path(self):
        for bits in itertools.product(range(2), repeat=8):
            for rule in ('winner', 'loser', 'neither'):
                w, l = schedule(bits, rule)
                self.assertEqual((sum(w),sum(l)), (8,8))
                self.assertEqual(measures(w,l)[0], 16 if rule == 'neither' else 9)
                if rule != 'loser':
                    self.assertEqual(max(l), 1)
                if rule != 'winner':
                    self.assertEqual(max(w), 1)

    def test_gap_count(self):
        for n in (1,4,8,12):
            pairs = sum(Fraction(n-d,2**(d-1)) for d in range(1,n))
            for rule in ('winner','loser'):
                self.assertEqual(mean(n,rule)[3:], (pairs, pairs/2 if rule=='loser' else 0, pairs/2))
