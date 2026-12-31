import unittest
from itertools import combinations, combinations_with_replacement
from fractions import Fraction
from advice import cut, risk, support, construct


class Advice(unittest.TestCase):
    def test_histograms(self):
        for n in range(1, 6):
            expected = {}
            for xs in combinations_with_replacement(range(5), n):
                if max(xs) == 0:
                    continue
                key = (sum(xs), sum(x * x for x in xs), max(xs))
                expected.setdefault(key, set()).add(n - xs.count(0))
            for key, values in expected.items():
                self.assertEqual(support(n, *key), sorted(values))
        self.assertEqual(support(4, 5, 8, 2), [])

    def test_exact_risk(self):
        g = [{1, 2}, {0}, {1, 3}, {0, 1, 2}, {0, 2}]
        for k in range(1, len(g) + 1):
            for flag in (False, True):
                vals = [
                    cut(g, set(a))
                    for a in combinations(range(len(g)), k)
                    if not flag or 0 in a
                ]
                self.assertEqual(risk(g, k, flag), Fraction(sum(vals), len(vals)))

    def test_single_loss(self):
        for x in (0, 10, 21):
            g = construct(x)
            self.assertEqual(cut(g, {0}), x)
            self.assertEqual(sum(cut(g, {i}) for i in range(len(g))), 21)
