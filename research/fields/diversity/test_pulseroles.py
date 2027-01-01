import os
import unittest
from itertools import combinations
import islanddates
from pulseroles import read, pairs, classify, bracket


class Roles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read(os.environ['PULSE_INPUT'])
        cls.groups = pairs(cls.rows)
        cls.dates = islanddates.read(os.environ['DATES_INPUT'])

    def test_complete_pairs(self):
        expected = set(combinations(['Baining','Onge','Sorong','Taiwan'],2))
        for target in ['Aru','Daa','Lembata','Tanimbar']:
            self.assertEqual({tuple(sorted([a.left,a.right])) for a,b in self.groups
                              if a.target==target},expected)
        self.assertEqual(len(self.groups),24)
        self.assertEqual([r.row for r in self.rows if r.distance is None],[54])

    def test_swap(self):
        for years in (25,27,30):
            self.assertEqual(classify(self.groups,3500,years),[3,13,8])
        self.assertEqual([(a.row,b.row) for a,b in self.groups
                          if a.positive() and b.positive()],[(39,40)])

    def test_endpoints(self):
        a,b = next(g for g in self.groups if g[0].row==39)
        self.assertLess(a.envelope()[1],421)
        self.assertGreater(b.envelope()[0],15530)
        t,se,_ = self.dates['Daa']['Sorong','Taiwan']
        self.assertLess(t+1.96*se,27*(b.values[1]-b.widths[1]))
        self.assertGreater(t-1.96*se,a.envelope()[1])

    def test_join(self):
        self.assertEqual(bracket(self.groups,self.dates,0),[14,4,0])
        self.assertEqual(bracket(self.groups,self.dates,1),[6,6,6])
