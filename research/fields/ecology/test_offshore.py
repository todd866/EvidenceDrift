import unittest
from collections import Counter
from itertools import combinations
from offshore import allocations, exact, WH1, WH2, MRH, add, all_at_springs, missing


class Check(unittest.TestCase):
    def test_exact(self):
        items = [0, 0, 1, 1, 1, 2]
        brute = Counter(
            tuple(c.count(i) for i in range(3)) for c in combinations(items, 3)
        )
        for c, p in allocations((1, 1, 1), (1, 2, 0)):
            self.assertEqual(p * 20, brute[c])

    def test_counts(self):
        self.assertEqual((WH1, WH2, MRH), ((6, 1, 1), (5, 0, 4), (3, 9, 0)))
        self.assertEqual(exact(WH1, MRH), exact(MRH, WH1))
        a = add(WH1, WH2)
        self.assertEqual(sum(missing(a, MRH)), 16)
        self.assertEqual(
            all_at_springs(a, MRH), sum(p for c, p in allocations(a, MRH) if c[2] == 5)
        )
