import unittest
from itertools import combinations
from oakflow import holm, conservative


class Oakflow(unittest.TestCase):
    def test_holm(self):
        # Independent check via closed testing with local Bonferroni tests.
        p = dict(enumerate([.002,.016,.016,.31,.89]))
        adj = holm(p)
        for i in p:
            expected = max(min(1,len(s)*min(p[j] for j in s)) for n in range(1,6)
                           for s in combinations(p,n) if i in s)
            self.assertEqual(adj[i], expected)

    def test_rounding(self):
        x = [(0.001,0.0003),(0.003,0.0006)]
        self.assertAlmostEqual(conservative(x),.003999/.000901)
        self.assertLess(conservative(x),.004/.0009)

    def test_dependence(self):
        draws = list(combinations(range(10),8))+[()]*675
        self.assertEqual(sum(len(s)>=8 for s in draws)*16,len(draws))
        for i in range(10):
            self.assertEqual(sum(i in s for s in draws)*20,len(draws))
