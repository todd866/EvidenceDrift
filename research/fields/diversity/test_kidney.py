import unittest
from fractions import Fraction
from itertools import combinations
from math import comb

from kidney import recover, tail


class Tests(unittest.TestCase):
    def test_enumerate(self):
        for N in range(1, 9):
            for n in range(N + 1):
                for K in range(N + 1):
                    counts = [
                        sum(x < K for x in group) for group in combinations(range(N), n)
                    ]
                    for k in range(min(n, K) + 2):
                        expected = Fraction(sum(c >= k for c in counts), comb(N, n))
                        self.assertEqual(tail(N, n, K, k), expected)

    def test_effective_counts(self):
        def row(K, k, p):
            return [None] * 4 + [K, k, K / 4, None, p]

        # All these backgrounds share the same expected fraction.
        rows = [row(3, 2, Fraction(3, 28))]
        self.assertEqual(list(recover(rows, 10)), [(8, 2, 0.0)])
        self.assertEqual(list(recover([row(3, 2, 0.87)], 10)), [])

    def test_complement(self):
        for K in (67, 81, 98, 104):
            for n, k in [(71, 3), (70, 2), (69, 1)]:
                low = sum(comb(K, j) * comb(16798 - K, n - j) for j in range(k))
                self.assertEqual(
                    tail(16798, n, K, k), 1 - Fraction(low, comb(16798, n))
                )
