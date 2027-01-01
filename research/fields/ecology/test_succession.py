import unittest
from itertools import product, combinations
from succession import disjoint, pairs


def exhaustive(edges):
    totals = []
    for n in range(len(edges) + 1):
        for subset in combinations(edges, n):
            if len({i for i, j, z in subset}) == len({j for i, j, z in subset}) == n:
                totals.append((n, sum(z for i, j, z in subset)))
    k = max(totals)[0]
    return k, min(t for n, t in totals if n == k), max(totals)[1]


class Checks(unittest.TestCase):
    def test_graphs(self):
        for scores in product((None, -1, 0, 1), repeat=6):
            edges = [(i // 3, i % 3, s) for i, s in enumerate(scores) if s is not None]
            self.assertEqual(disjoint(edges), exhaustive(edges))

    def test_filter(self):
        a = {"xy": (0, 0), 260: 1, 271: 3}
        b = {"xy": (0, 1), 260: 2, 271: 8}
        self.assertEqual(pairs([a], [b], 112, ()), [(0, 0, 1)])
        self.assertEqual(pairs([a], [b], 110, ()), [])
        self.assertEqual(pairs([a], [b], 112, (271,)), [])
