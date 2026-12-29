import unittest
from fractions import Fraction as F
from itertools import product

from evaluation.interaction import EXAMPLE, compatible, margins, summaries


class Interaction(unittest.TestCase):
    def test_exact_reports(self):
        both = list(compatible(EXAMPLE))
        self.assertEqual(len(both), 2)
        self.assertEqual(len(list(compatible(EXAMPLE, same_adjusted=False))), 19)
        self.assertEqual({margins(x) for x in both}, {margins(EXAMPLE)})
        self.assertEqual(
            {summaries(x) for x in both},
            {
                (F(13, 25), F(3, 4), F(21, 8), F(9, 32)),
                (F(13, 25), F(3, 4), F(33, 80), F(69, 56)),
            },
        )

    def test_brute_force_oracle(self):
        # Each paired margin is three. No positive entry can exceed two.
        base = (1, 2, 2, 1, 2, 1, 1, 2)
        expected = {x for x in product((1, 2), repeat=8) if margins(x) == margins(base)}
        self.assertEqual(set(compatible(base, same_adjusted=False)), expected)
        self.assertEqual(len(expected), 2)

    def test_undefined_odds(self):
        for x in [(0,) * 8, (1,) * 7, (True,) * 8]:
            with self.assertRaises(ValueError):
                list(compatible(x))
