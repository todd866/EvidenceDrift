import os
import unittest
from fractions import Fraction
from itertools import product

import witnesses as w


class Check(unittest.TestCase):
    def test_inputs(self):
        data = w.read(os.environ["WITNESS_BOOK"])
        x, _, Y, W, E, groups, _ = data
        totals, largest = w.exact(data)
        self.assertEqual(
            totals,
            [
                2611172041576,
                -1619185384625,
                45019830726842,
                819338101400,
                -17997349687065,
            ],
        )
        self.assertEqual(largest, 21417079273000)

        # Reverse orientation, rational arithmetic, difference of squares factored.
        def term(r):
            y, a, b, c, d = [Fraction(str(x[i, r][0])) for i in Y + W + E]
            return (a + b - c - d) * (4 * y - a - b - c - d)

        for g, s in zip(groups, totals, strict=True):
            self.assertEqual(sum(map(term, g)) * 10**12, s)
        scores = [sum(map(term, p)) for p in product(*groups)]
        self.assertEqual(sum(s > 0 for s in scores), 22)
        self.assertLess(sum(scores), 0)
        self.assertEqual(max(term(r) for g in groups for r in g) * 10**12, largest)

    def test_ward(self):
        z = [[0], [0.1], [9], [10]]
        self.assertTrue(w.clade(z, [0, 1]))
        self.assertFalse(w.clade(z, [1, 2]))
