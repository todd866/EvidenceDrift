import os
from fractions import Fraction
from pathlib import Path
import unittest
from hauaseason import extract, bounds, first_overlap, classify, SEASONS


class Check(unittest.TestCase):
    def setUp(self):
        self.folders,self.rows,self.data=extract(Path(os.environ['HAUA']))

    def test_inventory(self):
        from hauaseason import KEYS
        self.assertEqual([self.folders[k] for k in KEYS],[14,8,26,3,29,5,12,22,6,7,5,3])
        self.assertEqual([sum(r) for r in self.rows],[15,7,26,3,29,5,12,22,6,7,5,3])
        self.assertEqual(sum(self.folders.values()),140)

    def test_thresholds(self):
        for data,limits,want in zip(self.data,[(.1,1.6),(.6,2.),(2.2,3.6)],
                                    [[12,0,0,4],[10,1,1,2],[3,4,4,5]]):
            labels=[classify(r,*limits) for r in data]
            self.assertEqual([labels.count(s) for s in SEASONS],want)

    def test_trips(self):
        self.assertEqual(first_overlap([14,0,0,2],self.rows[4:]),5)
        self.assertEqual(first_overlap([13,0,1,0],self.rows[:4]),7)
        self.assertEqual(bounds(self.rows[:4],6)[1],Fraction(22,30))
        self.assertEqual(bounds(self.rows[4:],4)[1],Fraction(39,61))
