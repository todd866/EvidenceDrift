import os
import unittest
from highlands import read,union,common,LIMITS


class TestTiming(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b,cls.g=read(os.environ['PDF'],os.environ['AGES'])

    def test_thresholds(self):
        for limit,n in zip(LIMITS,[21,8,6,3]):
            self.assertEqual(sum(r[3]>limit for r in self.b),n)
            self.assertEqual(sum(r[3]-r[4]>limit for r in self.b),n)

    def test_union(self):
        self.assertEqual(union([(4,8),(2,5),(2,4),(9,9)]),[(2,8),(9,9)])

    def test_year_sets(self):
        def years(ranges):
            return {t for a,b in ranges for t in range(a,b+1)}
        for offset in (0,200,400,600):
            g=[((a-offset*c,b-offset*c),c,d) for (a,b),c,d in self.g]
            for mask in (False,True):
                coast,rest=[years(i for i,c,d in g if c==k and (d or not mask)) for k in (True,False)]
                for drop in {None}|{r[0] for r in self.b}:
                    block=[r for r in self.b if r[0]!=drop]
                    result=common(block,[r for r in g if r[2] or not mask])
                    self.assertEqual(years(result),coast & rest & years(r[1] for r in block))

    def test_dependency(self):
        self.assertEqual(common(self.b,self.g),[(505,550)])
        self.assertFalse(common([r for r in self.b if r[0]!='Melikane 2'],self.g))
        self.assertFalse(common(self.b,[r for r in self.g if r[2]]))
