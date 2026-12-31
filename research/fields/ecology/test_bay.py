import os
import unittest
from itertools import combinations
from pathlib import Path

import bay


class Bay(unittest.TestCase):
    def setUp(self):
        self.r, self.early, self.p, self.m = bay.samples(Path(os.environ["BAY_PDF"]))

    def test_moments(self):
        v = self.m
        self.assertEqual((len(v), sum(v), sum(i * i for i in v)), (17, 2207, 301503))
        self.assertEqual((len(self.r), len(self.early), len(self.p)), (16, 1, 2))
        self.assertEqual(sum((i - j) ** 2 for i, j in combinations(v, 2)), 254702)

    def test_ranks(self):
        a = self.r + self.early
        b = self.m + self.p
        s = sorted(a + b)
        doubled = sum(s.index(x) + len(s) - 1 - s[::-1].index(x) for x in a) - len(
            a
        ) * (len(a) - 1)
        self.assertEqual(doubled, 2 * 242 + 5)
        errors = len(b)
        for x in sorted(set(s)):
            errors += a.count(x) - b.count(x)
            if x == min(s):
                best = len(b)
            best = min(errors, best)
        self.assertEqual(best, 10)

    def test_deletions(self):
        a = self.r + self.early
        b = self.m + self.p
        for k in (1, 3, 6):
            self.assertGreater(
                min(map(sum, combinations(a, len(a) - k))) * (len(b) - k),
                max(map(sum, combinations(b, len(b) - k))) * (len(a) - k),
            )
