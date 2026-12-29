import unittest
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product

from evaluation.profile_code import catalogue, signature
from evaluation.profile_corners import diffs, endpoints
from evaluation.profile_data import present
from evaluation.profile_loss import bounds, evaluate, solve, summary


def partition(caps, d, k):
    # Independent brute force. Group by actual full marginal vectors.
    buckets = defaultdict(list)
    labels = list(product(range(2), repeat=d))
    for counts in product(*(range(n + 1) for n in caps)):
        margins = []
        for axes in combinations(range(d), k):
            for levels in product(range(2), repeat=k):
                margins.append(
                    sum(
                        y
                        for y, bits in zip(counts, labels)
                        if tuple(bits[j] for j in axes) == levels
                    )
                )
        buckets[tuple(margins)].append(counts)
    return list(buckets.values())


class Profiles(unittest.TestCase):
    def test_every_binary_table(self):
        for caps in [(1,) * 8, (0, 1, 2, 1, 1, 2, 1, 1)]:
            for order in range(4):
                for group in partition(caps, 3, order):
                    expected = [(min(z), max(z)) for z in zip(*group)]
                    tab = list(zip(caps, group[0]))
                    self.assertEqual(bounds(tab, order), expected)
                    if order == 2:
                        self.assertEqual(
                            expected[0][1] - expected[0][0] + 1, len(group)
                        )
                        for out in endpoints(tab):
                            self.assertIn(tuple(y for n, y in out), group)

    def test_simultaneous(self):
        arm = [(10, 5)] * 8
        self.assertEqual(bounds(arm, 2), solve(arm, 2))
        self.assertEqual(
            next(iter(diffs([arm, arm], Fraction(1, 10)))),
            (0, Fraction(-1, 5), Fraction(1, 5)),
        )
        self.assertTrue(all(x * y < 0 for _, x, y in diffs([arm, arm])))
        result = catalogue([arm, arm])
        self.assertEqual(
            (result["worlds"], result["answers"], result["same"]), (121, 3, 11)
        )
        self.assertEqual(signature([arm, arm], 0, 0), (0,) * 8)
        self.assertEqual(result["min_steps"], [None] * 8)

    def test_sparsity(self):
        arm = [(2, 1)] * 7 + [(0, 0)]
        self.assertTrue(all(l == h for l, h in bounds(arm, 2)))
        self.assertEqual(summary(list(evaluate([arm, arm])), 1)["ties"], 7)
        with self.assertRaises(ValueError):
            bounds([(3, 4)] * 4, 1)

    def test_input(self):
        for s in ["", "NA", " NaN "]:
            self.assertFalse(present(s))
        self.assertTrue(present("0"))

    def test_weighting(self):
        from evaluation.profile_weights import mass, weigh

        arm = [(2, 1)] * 4
        self.assertEqual(mass(arm), {-1: 1, 0: 16, 1: 1})
        for a, expect in [(True, 258 / 324), (False, 1 / 3)]:
            self.assertAlmostEqual(
                weigh([arm, arm], a)["truth_weight"], expect, places=5
            )
