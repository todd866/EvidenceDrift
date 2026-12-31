import unittest
from itertools import product
from fractions import Fraction as F

import sparring as s


class Mapping(unittest.TestCase):
    def test_definite(self):
        values = list(s.bounds())
        self.assertEqual((min(values), max(values)), (F(1019, 1676), F(1372, 1676)))

    def test_margins(self):
        for k in range(501):
            rows = s.witness(k)
            self.assertEqual(tuple(map(sum, rows)), (792, 1816, 39, 313))
            self.assertEqual(rows[0][0]+rows[0][1], 500)

    def test_extremes(self):
        for (skull, ht), v in s.contrasts():
            corners = [sum(n*v[i] for n, i in zip(s.ZONES[0], (6, 5, mid, bottom)))
                       / (2027*18) for mid, bottom in product((2, 3, 4), (0, 1))]
            self.assertEqual(s.ordered(v), [min(corners), sum(corners)/6, max(corners)])
            self.assertGreater(max(corners), 0)
            self.assertEqual(min(corners) > 0, skull == "atlas")

    def test_switch(self):
        v = dict(s.contrasts())["CT1500", "25"]
        for k in range(596):
            score = 279*v[6]+1092*v[5]+61*v[1]+(595-k)*v[3]+k*v[4]
            self.assertGreater(abs(score)*100000, 2027)
            self.assertEqual(score > 0, k >= 425)
