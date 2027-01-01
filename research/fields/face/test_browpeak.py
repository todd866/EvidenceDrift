import os
import unittest
from itertools import combinations
from browpeak import flips,read


class Audit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read(os.environ["DISSERTATION"])

    def test_table(self):
        self.assertEqual(len(self.rows),46)
        self.assertEqual(sum(len(r)==3 for r in self.rows),22)
        self.assertTrue(all(0<r[-1]<=r[1] for r in self.rows))
        self.assertEqual(sum(r[0]==47 for r in self.rows),16)

    def test_inversions(self):
        g = sorted((r for r in self.rows if len(r)==3 and r[0]==47),
                   key=lambda r:r[2])
        self.assertEqual(len(g),15)
        self.assertEqual(len(set(r[2] for r in g)),15)
        self.assertEqual(len(set(r[1] for r in g)),15)
        self.assertEqual(sum(a[1]>b[1] for a,b in combinations(g,2)),45)
        self.assertEqual(flips(g),45)
        self.assertEqual(flips(g[::-1],10),16)

    def test_touching_is_not_separation(self):
        g = [(47,110,30),(47,90,60)]
        self.assertEqual(flips(g,9),1)
        self.assertEqual(flips(g,10),0)
