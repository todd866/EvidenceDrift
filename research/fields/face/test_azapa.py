import os
import unittest
from itertools import product
from pathlib import Path

from scipy.stats import hypergeom, mannwhitneyu

import azapa as a


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.animals = a.read(Path(os.environ["AZAPA_DIR"]))

    def test_rank(self):
        counts = []
        for e, i in product((True, False), repeat=2):
            g = [z for z in self.rows if z.dental and z.early == e and z.injured == i]
            x, y = [[z.sr for z in h] for h in a.groups(g)]
            n = mannwhitneyu(x, y).statistic
            self.assertEqual((2 * n, 2 * len(x) * len(y)), a.score(g))
            counts.append((n, len(x) * len(y)))
        self.assertEqual(counts, [(60, 60), (122, 133), (44, 50), (19, 19)])

    def test_midpoints(self):
        self.assertEqual(
            [len(self.animals[k]) for k in ("terrestrial", "marine")], [18, 3]
        )
        for group, target in zip(a.groups(self.rows), [(20, 20), (2, 26)], strict=True):
            checks = [
                sum(abs(z.sr - m) < abs(z.sr - l) for z in group if z.dental)
                for l, m in product(self.animals["terrestrial"], self.animals["marine"])
            ]
            self.assertEqual((min(checks), max(checks)), target)

    def test_interaction(self):
        weights = [
            hypergeom.pmf(i, 78, 37, 15) * hypergeom.pmf(28 - i, 166, 89, 26)
            for i in range(16)
        ]
        self.assertAlmostEqual(
            a.interaction([(8, 37), (7, 41), (20, 89), (6, 77)]),
            sum(v for v in weights if v <= weights[8]) / sum(weights),
        )
