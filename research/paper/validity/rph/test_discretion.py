import itertools
import unittest
from fractions import Fraction as F

import judgement as j
import routing as r


class Discretion(unittest.TestCase):
    def test_greedy_against_all_small_allocations(self):
        cells = [(1,3),(2,0),(1,1),(0,0)]
        options = list(itertools.product(*(range(a+b+1) for a,b in cells)))
        for slots in range(9):
            yields = [sum(F(a*t, a+b) for (a,b),t in zip(cells,o) if a+b)
                      for o in options if sum(o) == slots]
            self.assertEqual(max(yields), r.best_expected(cells, slots))
        with self.assertRaises(ValueError):
            r.best_expected(cells, 9)

    def test_dutch_overlaps(self):
        for region, outside, worst, odds, one, two in [
            (r.CENTRAL, (186,1181,91,2999), (60,1006,82,2575), 1.87, 234.51, 330.70),
            (r.BRABANT, (67,1602,39,4641), (40,1602,36,4243), 2.94, 81.91, 113.80),
            ((*r.BRABANT[:2],r.from_margins(581,35,174,27)), (67,1602,39,4641),
             (40,1602,37,4242), 2.86, 81.91,113.07),
        ]:
            d = r.summary(*region)
            self.assertEqual(d["outside_A"], outside)
            self.assertEqual(d["at_worst_neither"], worst)
            self.assertGreater(d["min_OR_neither"], odds)
            self.assertEqual([round(d[k],2) for k in ("best_A","best_AB")], [one,two])
            self.assertLess(d["best_AB"], d["observed"])

    def test_alternative_histories(self):
        self.assertEqual((j.BOTH, j.EXTRA), (170,21))
        k = set()
        for added, model in j.extra_tables():
            self.assertEqual(model.size,415)
            self.assertEqual(j.HIGH.minus(added),model)
            self.assertEqual(added.severe >= 3, model.severe < F(60*415,436))
            k.add(added.severe)
        self.assertEqual(k, set(range(22)))
        self.assertEqual(j.app()["higher_added_removed"], (217,34))
        self.assertEqual(j.flips(597,415,348), (67,431))
        self.assertEqual(j.flips(597,137,20), (117,157))
        self.assertEqual(j.app()["observed"], (51,253))

    def test_ratio_columns(self):
        printed = [(.95,.92,.99,.01),(1.,.99,1.,.13),(.92,.87,.98,.006),
                   (.99,.98,1.,.02),(.97,.93,1.03,.32),(1.,.99,1.01,.67)]
        for i, (counts, expected) in enumerate(zip(j.RATES.values(), printed, strict=True)):
            got = j.scales(*counts)
            self.assertEqual(tuple(round(v,3 if i == 2 and k == 3 else 2)
                                   for k,v in enumerate(got["exp_difference"])), expected)
            self.assertNotEqual(round(got["rr"][0],2), expected[0])
        self.assertEqual(round(j.scales(*j.PRINTED_BRABANT)["exp_difference"][-1],2), .79)

    def test_precision(self):
        self.assertEqual(j.precision(1131,4)[2], 24608)
        self.assertEqual(j.precision(1131,4,simultaneous=True)[2], 55904)
        self.assertAlmostEqual(j.precision(1131,4)[1]/j.precision(1131,0)[1], 4)
        self.assertEqual(r.Split(1,2,2,4).information(), 0.)

    def test_nested_questions(self):
        import observability as o
        target = {"model_positive":415, "clinician_positive":191,
                  "app_high":[51,168,9,208], "app_low":[0,34,0,127]}
        count = 0
        for k in range(22):
            signs = set()
            for x in range(61-k):
                rows = o.world(k,x)
                self.assertEqual(o.projection(rows),target)
                self.assertEqual([t.volume for t in rows], [90,108,21,34])
                self.assertEqual((rows[2].severe, rows[0].severe), (k,x))
                sign = o.yield_at(k,x) >= 51
                signs.add(sign)
                count += 1
                if k == 3:
                    self.assertEqual(sign, x<=7 or x>=45)
            self.assertEqual(signs,{True,False})
        self.assertEqual(count,1111)
        self.assertEqual(o.yield_at(3,23),F(8623,245))
        self.assertEqual(o.yield_at(3,48),F(13053,245))
