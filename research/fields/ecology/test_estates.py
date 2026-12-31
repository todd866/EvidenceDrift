import os
import unittest
from itertools import product
from pathlib import Path

import estates as e


class Estates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = e.robberg(Path(os.environ["BAY_PDF"]))
        cls.m = [
            x
            for x, _ in e.matjes(Path(os.environ["GENOME_BOOK"]))
            if 2000 <= x.age <= 4500
        ]

    def test_columns(self):
        self.assertEqual(
            [
                (len(v), sum(x.n for x in v), sum(x.c for x in v))
                for v in [self.r, self.m]
            ],
            [(6, 965, -741), (3, 393, -406)],
        )
        self.assertEqual(sum(a.n > b.n for a, b in product(self.r, self.m)), 18)

    def test_distinct(self):
        a = e.Entry(100, 0, 1, 1)
        b = e.Entry(200, 0, 2, 2)
        self.assertEqual(min(c for c, *_ in e.match([a, b], [a, a], 2)), 100)
        self.assertEqual(min(e.span([a, b], [a, a], 0)), 100)

    def test_dates(self):
        for h, expected in [(0, 390), (2, 0)]:
            widths = list(e.span(self.r, self.m, h))
            self.assertEqual((len(widths), min(widths)), (120, expected))
            scores = list(e.match(self.r, self.m, 3, -595 if h == 0 else -630, h))
            self.assertEqual(min(x[0] for x in scores), (expected + 1) // 2)
            self.assertEqual(min(x[1] for x in scores), 71)
