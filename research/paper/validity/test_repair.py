import unittest
from fractions import Fraction
from itertools import product

from repair import fisher, repairs


class Audit(unittest.TestCase):
    def test_exhaustive(self):
        for n, m in product(range(1, 6), repeat=2):
            for a, b, d in product(range(n + 1), range(m + 1), range(n + m + 1)):
                costs = {
                    (i, d - i): abs(i - a) + abs(d - i - b)
                    for i in range(n + 1)
                    if 0 <= d - i <= m
                }
                self.assertEqual(
                    {(x, y) for x, y, *_ in repairs(a, b, n, m, d)},
                    {z for z, c in costs.items() if c == min(costs.values())},
                )

    def test_exact(self):
        self.assertEqual(fisher(0, 3, 3, 3), Fraction(1, 10))
        self.assertEqual(fisher(0, 3, 3, 0), 1)
        for a in range(4):
            self.assertEqual(fisher(a, 3, 4, 3), fisher(3 - a, 4, 3, 3))

    def test_case(self):
        rows = list(repairs(56, 46, 242, 296, 99))
        self.assertEqual([x for x, *_ in rows], [53, 54, 55, 56])
        self.assertTrue(all(rd > 0 for _, _, rd, _ in rows))
        self.assertEqual(
            [round(float(p), 6) for *_, p in rows],
            [0.073219, 0.043762, 0.024987, 0.013617],
        )

    def test_invalid(self):
        with self.assertRaises(ValueError):
            list(repairs(57, 1, 56, 45, 99))
