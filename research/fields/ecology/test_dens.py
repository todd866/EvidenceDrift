import os
import unittest
from itertools import combinations
from dens import N, bounds, pdf, read, tail, later


class TestCave(unittest.TestCase):
    def test_plots(self):
        with pdf.open(os.environ["ART"]) as a, pdf.open(os.environ["BOOK"]) as b:
            rows = dict(read(a, b))
        self.assertEqual(len(rows), 7)
        self.assertEqual(sum(N), 723)
        for layer, (c,d,p,q,t,u) in rows.items():
            self.assertLess(max(abs(c-d),abs(p-q)), .4)
            if layer in ("5B","5C"):
                self.assertTrue(9.8 < t/u < 10.2)
                self.assertTrue(u < c < t)
            else:
                self.assertEqual((t,u), (0,0))

    def test_later(self):
        with pdf.open(os.environ["SUP"]) as doc:
            rows = list(later(doc))
        for _,n,c,t in rows:
            self.assertLess(t, c)
            self.assertTrue(7 < t < 9 if n in (301,901) else t < 5)

    def test_bounds(self):
        for c in range(7):
            for t in range(7):
                joint = {len(set(range(c)).intersection(s)) for s in combinations(range(6),t)}
                self.assertEqual(bounds(6,c,t), (min(joint),max(joint)))

    def test_pool(self):
        cases = list(combinations(range(8),4))
        self.assertAlmostEqual(tail(8,3,4,2),
                               sum(sum(i<3 for i in s)>=2 for s in cases)/len(cases))
