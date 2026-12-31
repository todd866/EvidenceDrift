import unittest
from fractions import Fraction as F
from paired_metrics import exact_auc,resolutions
from paired_logit import audit,exact_tails


class Model(unittest.TestCase):
    strata=[(40,17,21),(125,13,30),(584,91,118)]

    def test_tails(self):
        self.assertEqual(exact_tails([2,1,1]),[1,F(1,2),F(1,2)])
        with self.assertRaises(ValueError):
            exact_tails([0])

    def test_scores(self):
        self.assertEqual(exact_auc([2,2],[0,2],[0,1]),1)
        self.assertEqual(exact_auc([2,2],[1,1],[0,1]),F(1,2))
        self.assertEqual(exact_auc([2,2],[0,2],[1,0]),0)

    def test_identification(self):
        rows=list(audit(self.strata,39))
        self.assertEqual(len(rows),252)
        self.assertEqual(len({r[3:5] for r in rows}),1)
        self.assertEqual({r[-1] for r in rows},{0,1})
        self.assertEqual(list(resolutions(self.strata,39)),[
            (2,0,11,1,37,4),(2,1,78,9,4,10),(3,0,93,18,5,27),
            (3,1,252,252,1,0),(4,0,252,252,1,0),(4,1,252,252,1,0)])
