import unittest
from gurgy import patches, cliques, null, analyze


class Check(unittest.TestCase):
    def test_ties(self):
        self.assertEqual(patches({0: 0, 1: 1, 2: 1}, 2), [{0, 1}, {0, 2}])

    def test_partition(self):
        triangle = {frozenset(p) for p in [(1, 2), (1, 3), (2, 3)]}
        self.assertEqual(cliques(range(5), triangle), [{1, 2, 3}])
        with self.assertRaises(AssertionError):
            cliques(range(5), triangle - {frozenset([1, 2])})

    def test_matching(self):
        groups = {i: 0 for i in range(4)}
        e = {frozenset((0, 1)), frozenset((2, 3))}
        m = null(groups, e)
        self.assertEqual(m[0, 2], (1 / 3, 2 / 3))
        self.assertEqual(m[0, 3], (1, 0))
        d = {i: {j: abs(i - j) for j in groups} for i in groups}
        t = analyze(d, groups, e, e, 2)
        self.assertEqual(t[:2], (2, 2))
        self.assertEqual(t[4:7], (0.75, 0.75, 0.75))
