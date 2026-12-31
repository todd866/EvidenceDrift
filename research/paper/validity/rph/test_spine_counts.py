from itertools import combinations, product
from unittest import TestCase

from scipy.stats import kruskal
from spine_counts import (category_groups, exact_pair, feasible, minimal_change,
                          moment_groups, partitions, replay)


class SpineCountsTest(TestCase):
    def test_binary_matrices(self):
        margins = set()
        for cells in product((0, 1), repeat=9):
            rows = [cells[j:j+3] for j in (0, 3, 6)]
            margins.add((tuple(sorted(map(sum, rows), reverse=True)),
                         tuple(map(sum, zip(*rows)))))
        for cols in product(range(4), repeat=3):
            for v in product(range(4), repeat=3):
                if v == tuple(sorted(v, reverse=True)):
                    self.assertEqual(feasible(v, cols), (v, cols) in margins)
        for k in range(1, 4):
            for s in range(1, 10):
                self.assertCountEqual(partitions(s, k, 3),
                                      [v for v in product(range(1, 4), repeat=k)
                                       if sum(v) == s and v == tuple(sorted(v, reverse=True))])

    def test_pair(self):
        # Independent pairwise wins minus losses for every labelled split.
        vals = (0, 0, 1, 1, 1, 3, 4)
        def distance(indices):
            return abs(sum((x > y) - (x < y)
                           for i, x in enumerate(vals) if i in indices
                           for j, y in enumerate(vals) if j not in indices))
        choices = list(combinations(range(len(vals)), 3))
        for ix in choices:
            a = tuple(vals[i] for i in ix)
            b = tuple(x for i, x in enumerate(vals) if i not in ix)
            self.assertEqual(exact_pair(a, b),
                             sum(distance(j) >= distance(ix) for j in choices)/len(choices))

    def test_reconstructions(self):
        scenarios = list(replay(moment_groups(), True))
        self.assertEqual(len(scenarios), 4)
        self.assertEqual(sum(kruskal(*minimal_change(v)).pvalue < .05
                             for v, *_ in scenarios), 2)
        linked = list(replay(category_groups()))
        self.assertEqual(len(linked), 301)
        self.assertEqual(sum(p < .05 for _, p, _, _ in linked), 9)
        for v, _, ds, ad in linked + scenarios:
            self.assertGreater(ds, .21)
            self.assertLess(ad, .029)
