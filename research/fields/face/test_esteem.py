import unittest
from itertools import product
from esteem import OUTCOMES, Q, partition, exposure, histories


class Esteem(unittest.TestCase):
    def test_inverse(self):
        for f, i in OUTCOMES.values():
            a, b, shared, total = partition(f, i)
            self.assertEqual(total, Q(f*f+i*i, 1_000_000-651**2)
                             - Q(2*651*f*i, 1000*(1_000_000-651**2)))
            self.assertEqual(a+b+shared, total)
            self.assertEqual(partition(i, f), (b, a, shared, total))

    def test_enumerate(self):
        # Ten independent Bernoulli calls, enumerate all possible hit sequences.
        for n in (1, 2, 5, 10):
            loads = [10//n]*n + [0]*(10-n)
            hits = distinct = peak = 0
            for seq in product((0, 1), repeat=10):
                w = Q(9**(10-sum(seq)), 10**10)
                hits += w*sum(seq)
                distinct += w*len({j % n for j, hit in enumerate(seq) if hit})
                peak += w*any(seq[::n])
            self.assertEqual(exposure(loads, Q(1,10)), (hits, distinct, peak))

    def test_bouts(self):
        rows = list(histories())
        self.assertEqual(len(rows), 10)
        for name, risk, bouts, hits, people, peak in rows:
            self.assertEqual(hits, risk*10+bouts)
            count = 2 if name == 'delegation' else 10
            self.assertEqual(peak, 1-(1-risk)**(10//count)*Q(9,10)**bouts)
            self.assertEqual(people, count*peak+(10-count)*Q(bouts,10))
