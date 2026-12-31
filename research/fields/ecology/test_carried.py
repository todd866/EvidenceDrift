import unittest
from fractions import Fraction
from itertools import product
from math import factorial, prod

import carried as c


class Check(unittest.TestCase):
    def test_conditional_law(self):
        # Enumerate small tables independently, filtering full two-way margins.
        for example in [
            ((2, 0), (1, 3), (1, 1), (2, 0)),
            ((2, 1, 1), (0, 1, 2), (1, 1, 0), (2, 0, 1)),
        ]:
            coast, natural, inland, other = example
            expected = {}
            for x in product(range(sum(inland) + 1), repeat=len(inland)):
                if sum(x) != sum(inland):
                    continue
                a = [i + j - k for i, j, k in zip(coast, inland, x, strict=True)]
                b = [i + j - k for i, j, k in zip(natural, coast, a, strict=True)]
                d = [i + j - k for i, j, k in zip(other, inland, x, strict=True)]
                cells = a + b + list(x) + d
                if min(cells) < 0:
                    continue
                expected[x] = Fraction(1, prod(map(factorial, cells)))
            got = c.margins(*example)
            self.assertEqual(set(expected), set(got))
            for key, w in expected.items():
                self.assertEqual(
                    Fraction(got[key], sum(got.values())), w / sum(expected.values())
                )

    def test_two_classes(self):
        self.assertEqual(
            c.raw_weights((1, 1), (1, 1)), {(0, 2): 1, (1, 1): 4, (2, 0): 1}
        )
        self.assertEqual(c.tail(c.raw_weights((1, 1), (1, 1)), (0, 2)), 1 / 3)

    def test_reversal(self):
        a, t, b = (61, 49, 107), (3, 18, 6), (160, 10, 13)
        self.assertAlmostEqual(c.tail(c.raw_weights(a, t), t), 0.0000265509, 9)
        for n, p in [((12, 1, 2), 0.115797), ((12, 1, 3), 0.0720496)]:
            self.assertAlmostEqual(c.tail(c.margins(a, n, t, b), t), p, 6)
            self.assertAlmostEqual(c.tail(c.margins(t, b, a, n), a), p, 6)
