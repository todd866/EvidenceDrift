import unittest
from collections import Counter
from itertools import combinations, product

from beadjoins import ZERO, add, flags, margins, triples


class Checks(unittest.TestCase):
    def test_exact(self):
        for statistic in (flags, triples):
            for degrees in ((1, 1, 1), (3, 3, 2, 1), (4, 2, 1, 1)):
                brute = {}
                for sets in product(*(combinations((0, 1, 3, 5), d) for d in degrees)):
                    counts = tuple(sum(i in s for s in sets) for i in range(6))
                    total = ZERO
                    for s in sets:
                        total = add(total, statistic(set(s)))
                    brute.setdefault(counts, Counter())[total] += 1
                for counts, expected in brute.items():
                    self.assertEqual(margins(degrees, counts, statistic), expected)

    def test_forced(self):
        self.assertEqual(margins([4], (1, 1, 0, 1, 0, 1)), {(1, 1, 1, 1): 1})

    def test_smoothing(self):
        self.assertEqual(flags({0, 1, 3, 5}, False), (0, 1, 0, 0))

    def test_distinct(self):
        self.assertEqual(triples({0, 1, 5}), (0, 1, 0, 0))
        self.assertEqual(triples({0, 1, 3, 5}), ZERO)
