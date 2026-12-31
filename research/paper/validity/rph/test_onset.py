import unittest
from onset import (GROUP,POOR,NEG,SIZE,EVENT,WORLDS,auc,benefit,partition,
                   summaries,italian,F)


class Onset(unittest.TestCase):
    def test_margin_preservation(self):
        def projections(name):
            table = partition(name)
            for r in table:
                self.assertTrue(all(0<=a<=b for a,b in zip(r[3:],r[:3])))
            self.assertEqual(tuple(sum(r[:3]) for r in table),SIZE)
            self.assertEqual(tuple(sum(r[3:]) for r in table),EVENT)
            groups = tuple(map(sum,zip(*table)))
            self.assertEqual(groups,(2097,1406,2767,400,1051,1016))
            return tuple(r[:3]+(sum(r[3:]),) for r in table),groups
        self.assertEqual(projections("A"),projections("B"))
        self.assertEqual(tuple(round(v,2) for v in summaries()),(.74,-.28,.52,.22))

    def test_utility(self):
        for name,value,net in (("A",.822127,243),("B",.567667,-37)):
            y=WORLDS[name]
            self.assertAlmostEqual(float(auc(NEG,y)),value,places=6)
            self.assertEqual(benefit(NEG,y),F(net,3*2097))
        self.assertEqual(auc([1230],[182]),F(1,2))

    def test_joint(self):
        rows = list(italian())
        self.assertEqual(len(rows),35)
        self.assertIn(POOR,rows)
        self.assertAlmostEqual(float(auc([1230,262],[182,228])),.762337,places=6)
        for a,b,c,d in rows:
            self.assertEqual((a+b+c+d,b+d,c+d),(532,143,195))
            self.assertEqual(c*GROUP[0]>a*GROUP[2],d<=137)
