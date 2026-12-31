import unittest
from itertools import permutations

import patchtrial as p


class PatchTrial(unittest.TestCase):
    def check_margins(self, c):
        a, b, n = p._scale(p.TXA_6M, p.PLACEBO_6M)
        self.assertEqual(c.mass, c.denominator)
        self.assertEqual(c.denominator, n)
        self.assertTrue(all(min(row) >= 0 for row in c.matrix))
        self.assertEqual(tuple(map(sum, c.matrix)), a)
        self.assertEqual(tuple(map(sum, zip(*c.matrix))), b)

    def test_margins(self):
        for scores, n, percentages in (
            (p.TXA_6M, 572, [215, 0, 157, 91, 259, 152, 86, 40]),
            (p.PLACEBO_6M, 559, [258, 4, 120, 84, 258, 143, 79, 55]),
        ):
            self.assertEqual(sum(scores), n)
            self.assertEqual([round(x*1000/n) for x in scores], percentages)
        self.assertEqual([sum(s[4:]) for s in (p.TXA_6M, p.PLACEBO_6M)], [307, 299])

    def test_bounds_and_witnesses(self):
        for op, bounds in ((p.gt, (1135, 18277)), (p.lt, (375, 18215)), (p.eq, (0, 23086))):
            for (n, c), expected in zip(p.ordinal_bounds(relation=op), bounds):
                self.check_margins(c)
                self.assertEqual(c.denominator, 24596)
                self.assertEqual(n, expected)
                self.assertEqual(sum(v for i, row in enumerate(c.matrix)
                                     for j, v in enumerate(row) if op(i, j)), n)

    def test_against_enumeration(self):
        for op in (p.gt, p.lt, p.eq):
            scores = [sum(op(a,b) for a,b in zip([1,2,2,3], perm))
                      for perm in permutations([1,1,2,3])]
            self.assertEqual([n for n, _ in p.ordinal_bounds((1,2,1), (2,1,1), op)],
                             [min(scores), max(scores)])

    def test_survival_monotone_examples(self):
        for scores in ({3}, {4}, {5}, {5,6,7,8}):
            c = p.survival_witness(scores)
            self.check_margins(c)
            self.assertEqual(sum(c.matrix[0][1:]), 0)
            self.assertEqual(sum(row[0] for row in c.matrix[1:]), 1047)
            self.assertEqual(sum(c.matrix[i-1][0] for i in scores), 1047)

    def test_missing(self):
        self.assertEqual(p.threshold_bounds(p.TXA_6M, 657)[4], (307/657, 392/657))
        self.assertEqual(p.threshold_bounds(p.PLACEBO_6M, 643)[4], (299/643, 383/643))
        self.assertEqual(p.threshold_bounds(p.TXA_6M, 657)[0], (1., 1.))
        with self.assertRaises(ValueError):
            p.threshold_bounds(p.TXA_6M, 570)

    def test_victoria(self):
        self.assertEqual([(sum(a),sum(b)) for a,b,_ in p.VICTORIA], [(268,261),(264,255)])
        self.assertEqual([p.crossing(*v) for v in p.VICTORIA], [25,27])

    def test_timing(self):
        self.assertEqual(tuple(map(sum,zip(*p.DELAY))), (306,571,298,557))
        self.assertAlmostEqual(p.heterogeneity()[1], .133873736)
