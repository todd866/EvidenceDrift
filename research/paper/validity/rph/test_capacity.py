import csv
import unittest
from fractions import Fraction as F
from pathlib import Path

import capacity as c


class Capacity(unittest.TestCase):
    def test_ledger(self):
        with Path(__file__).with_name("app_follow.csv").open() as f:
            data = list(csv.DictReader(f))
        self.assertEqual(len(data),23)
        self.assertEqual(sum(x["status"]=="linked" for x in data),14)
        self.assertEqual(sum(x["source"]=="MED" for x in data),20)
        self.assertEqual({x["id"] for x in data if "31.8" in x["numeric_candidates"]},
                         {"38737811","41995835"})

    def test_precision(self):
        self.assertEqual(len(list(c.rows())),21)
        bad = [(r["region"],r["cut"]) for r in c.rows() if not list(c.options(r))]
        self.assertEqual(bad,[("Utrecht","0.015")])
        for r in c.rows():
            self.assertTrue(list(c.options(r,False)))
        self.assertEqual(c.envelope("Utrecht",4510),(586,641))
        self.assertEqual(c.envelope("Brabant",13246),(901,1060))
        self.assertEqual(c.envelope("Brabant",13252),(901,1060))

    def test_cumulative_blocks(self):
        for k in range(586,642):
            a=b=wins=0
            points=[]
            for tp,fp,within in c.auc_witness(k):
                self.assertTrue(0<=within<=tp*fp)
                wins += a*fp+within
                a+=tp
                b+=fp
                points.append((a,b))
            self.assertEqual((a,b),c.N["Utrecht"])
            self.assertIn((k,4510-k),points)
            self.assertEqual(round(wins/(a*b),3),.850)
            for r in c.rows():
                if r["region"]=="Utrecht":
                    self.assertTrue(set(points).intersection(c.options(r,r["cut"]!="0.015")))

    def test_yield_bounds_against_small_prefixes(self):
        from itertools import combinations
        from unittest.mock import patch
        for pos in combinations(range(8),3):
            k=sum(x<4 for x in pos)
            with patch.object(c,"options",return_value=[(k,4-k)]), patch.dict(c.N,{"toy":(3,5)}):
                for n in range(9):
                    lo,hi=c.bounds({"region":"toy"},n)
                    self.assertTrue(lo<=sum(x<n for x in pos)<=hi)

    def test_clinical_cost(self):
        for r in c.rows():
            if r["region"]=="Utrecht":
                lo,hi=c.utility(r)
                if r["cut"] in {"0.02","0.03","0.04","0.05"}:
                    self.assertLess(hi,0)
                else:
                    self.assertGreater(lo,0)
        self.assertLess(c.band("Utrecht","0.02","0.03")[1],F(13,1000))
        self.assertGreater(c.band("Utrecht","0.015","0.02")[0],F(28,1000))
