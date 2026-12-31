import os
import unittest
from itertools import combinations, permutations
from math import dist
from pathlib import Path

import openpyxl

from maternal import design, gaps, load, matchings


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ["MATJES"])
        cls.counts, cls.rows, cls.other = load(cls.root)

    def test_counts(self):
        b = openpyxl.load_workbook(self.root / "book.xlsx", read_only=True)
        labels = [
            s.strip()
            for (s,) in b["Supplementary Data File 1"].iter_rows(
                min_row=3, max_row=30, min_col=21, max_col=21, values_only=True
            )
        ]
        b.close()
        self.assertEqual(len([s for s in labels if s.startswith("L0d")]), 23)
        self.assertEqual(self.counts, {"L0d": 23, "L0g": 1, "L0a": 2, "L3d": 2})
        self.assertEqual(len(self.other), 14)

    def test_rank(self):
        r = self.rows
        pairs = list(combinations(range(8), 2))
        distances = [dist(r[i][5:7], r[j][5:7]) / 10 for i, j in pairs]
        values = set(permutations("11122233"))
        self.assertEqual(len(values), 560)

        def value(labels):
            return sum(
                d
                for d, (i, j) in zip(distances, pairs, strict=True)
                if labels[i] == labels[j]
            )

        actual = value([x.label[3] for x in r])
        self.assertEqual(sum(value(v) <= actual + 1e-8 for v in values), 2)
        _p, m, i, subset = design(r)
        self.assertEqual((len(m), int(subset.sum())), (280, 10))
        self.assertAlmostEqual(m[i] @ distances, actual)
        self.assertAlmostEqual(min(m @ distances), actual)

    def test_time(self):
        rows = self.rows
        matches = list(matchings(rows))
        self.assertEqual(len(matches), 210)
        self.assertEqual(
            sum(sum(abs(a.age - b.age) for a, b in m) <= 1300 for m in matches), 7
        )
        self.assertEqual(
            sorted(
                gaps((a, b))[2] for a, b in combinations(rows, 2) if a.label == b.label
            ),
            [322, 680],
        )
