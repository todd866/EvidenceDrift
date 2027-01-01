from collections import Counter
from itertools import combinations
from unittest import TestCase
import numpy as np
from shorecuts import cut, random_connected, width


def connected(cells):
    seen = 1
    for _ in range(3):
        for c in cells:
            if c & seen:
                seen |= c
    return seen==15


class Cuts(TestCase):
    def test_subsets(self):
        for rows in combinations([3,5,6,9,10,12,7,11,13,14,15],4):
            items = rows+(rows[0],)
            c = Counter(items)
            least = 6
            for k in range(6):
                results = [connected(v) for v in combinations(items,k)]
                if not all(results):
                    least = min(least,5-k)
                self.assertAlmostEqual(random_connected(c,k),sum(results)/len(results))
            self.assertEqual(cut(c),least)

    def test_width(self):
        codes = np.array([3,6,12,9,15])
        distances = np.array([2,4,3,7,1])
        for bits in range(32):
            ok = np.array([bool(bits&(1<<i)) for i in range(5)])
            got = width(codes,distances,ok)
            self.assertEqual(got,min((w for w in distances if
                connected(codes[ok & (distances<=w)])),default=np.inf))

    def test_multisite(self):
        self.assertEqual(cut(Counter([15,15,3])),2)
        self.assertEqual(cut(Counter([3,12])),0)
