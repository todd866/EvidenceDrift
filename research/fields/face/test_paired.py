import unittest
from itertools import product
from fractions import Fraction
from paired import same_face, recover, exact


class Check(unittest.TestCase):
    def test_pair_bounds(self):
        # 0 other, 1 face only, 2 site. All possible small matched tables.
        tables = {}
        for left, right in product(product(range(3), repeat=4), repeat=2):
            k = sum(bool(x and y) for x, y in zip(left, right))
            if k:
                gap = sum((x == 2) - (y == 2) for x, y in zip(left, right) if x and y)
                key = (
                    left.count(2),
                    right.count(2),
                    4 - left.count(0),
                    4 - right.count(0),
                )
                tables.setdefault(key, set()).add((k, gap))
        for key, expected in tables.items():
            self.assertEqual(set(same_face(*key, 4)), expected)

    def test_recover(self):
        for i in range(79):
            self.assertEqual(recover(round(i * 100 / 78)), i)

    def test_exact(self):
        self.assertEqual(exact(0, 0), 1)
        self.assertEqual(exact(1, 5), Fraction(14, 64))
