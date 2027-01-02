import os
import unittest
from math import pi
from quartilemix import *


class Mixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ds = list(tables(os.environ['TABLE_XML']))

    def test_support(self):
        for d in self.ds:
            self.assertEqual(list(map(sum,counts(d,2))),[0,1,112,763])
            with self.assertRaises(ValueError):
                normal(counts(d,2)[0])

    def test_endpoints(self):
        top = list(map(normal,counts(self.ds[0],2)[2:]))
        grid = [(i/8,j/8,(8-i-j)/8) for i in range(9) for j in range(9-i)]
        for rows,m in [(top,2),([(1,0,0),*top],1)]:
            lo,hi = bounds(rows,m)
            self.assertAlmostEqual(lo,balanced(rows+[average(rows)]*m))
            values = [balanced(rows+list(t)) for t in product(grid,repeat=m)]
            self.assertGreaterEqual(min(values),lo-1e-12)
            self.assertAlmostEqual(max(values),hi)

    def test_information(self):
        for d in self.ds:
            for s in range(3):
                top = counts(d,s)[2:]
                p = {(s,k,q):v/sum(r) for q,r in enumerate(top) for k,v in enumerate(r)}
                self.assertAlmostEqual(info(p,1,2),metrics(d,s)['Q3-Q4 equal'])
        self.assertAlmostEqual(angle([(1,0,0),(0,1,0)]),pi)

    def test_ranking(self):
        for d in self.ds:
            a,b,c = [metrics(d,s) for s in range(3)]
            self.assertGreater(a['Q3-Q4 equal'],b['Q3-Q4 equal'])
            self.assertGreater(b['Q3-Q4 equal'],c['Q3-Q4 equal'])
            self.assertLess(b['Q3-Q4 total variation'],c['Q3-Q4 total variation'])
            self.assertLess(b['all equal min'],c['all equal min'])
            self.assertLess(c['Q1 Q2 free min'],b['all equal min'])
            self.assertGreater(c['Q1 Q2 free max'],a['all equal max'])
