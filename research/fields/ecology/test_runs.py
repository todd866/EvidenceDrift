import unittest
from fractions import Fraction
from itertools import product
from runs import select, counts, crossing, completions, contrast


def row(team, rank, office):
    return {
        135: 7,
        136: 5,
        146: 3,
        245: team,
        259: 1,
        260: 2,
        312: 2 if rank else 1,
        318: 3 if rank else 1,
        335: 3 if office else 2,
        339: 1,
        340: 1,
    }


class Runs(unittest.TestCase):
    def test_select(self):
        r = row(4, True, True)
        rows = [r] + [
            r | {k: v} for k, v in [(135, 6), (146, 2), (245, None), (136, 4)]
        ]
        self.assertEqual(len(select(rows)), 3)
        self.assertEqual(select(rows, True), [r])
        self.assertEqual(counts([r]), (1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 0))

    def test_completions(self):
        a, b = row(4, True, False), row(4, False, True)
        cases = list(completions([a, b | {245: None}], [b, a | {245: None}]))
        expected = [
            contrast([a] + [b] * i, [b] + [a] * j) for i, j in product((0, 1), repeat=2)
        ]
        self.assertCountEqual(cases, expected)

    def test_weight(self):
        for p in range(101):
            w = Fraction(p, 100)
            lhs = (29 * w + 5 * (1 - w)) / 34
            rhs = (w + 10 * (1 - w)) / 15
            self.assertEqual(
                lhs > rhs, w > crossing(Fraction(401, 510), Fraction(-53, 102))
            )
