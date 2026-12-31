from functools import cache
import unittest
from itertools import combinations
from math import hypot
from statistics import NormalDist
from springs import match, ages, OSL, witnesses, union


data = cache(ages)


class Chronology(unittest.TestCase):
    def test_one_date(self):
        for _, m, s in data():
            for mu, sd in OSL:
                normal = NormalDist(mu - m, hypot(s, sd))
                expected = normal.cdf(1) - normal.cdf(-1)
                self.assertAlmostEqual(
                    match((mu, sd), [("one", m, s)], 1), expected, places=8
                )

    def test_endpoints(self):
        for k in (1, 2):
            intervals = [(m - k * s, m + k * s) for _, m, s in data() if m > 90]
            ends = [b for a, b in intervals]
            needed = min(
                n
                for n in range(1, 6)
                if any(
                    all(any(a <= t <= b for t in points) for a, b in intervals)
                    for points in combinations(ends, n)
                )
            )
            self.assertEqual(len(witnesses(intervals)), needed)
            self.assertEqual(needed, 4 - k)
        self.assertEqual(len(union(intervals)), 1)
        self.assertAlmostEqual(
            min(max(abs(105.2 - a), abs(105.2 - b)) for a, b in intervals), 2.9
        )
