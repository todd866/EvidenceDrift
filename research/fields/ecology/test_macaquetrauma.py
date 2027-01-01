import unittest
from itertools import product
from macaquetrauma import rows, erase, relative, bounds


class Trauma(unittest.TestCase):
    def test_counts(self):
        for o,e in rows:
            self.assertEqual(sum(o)*10, sum(e))
        self.assertEqual(sum(sum(o) for o,e in rows), sum([455,34,64,870,20,513]))

    def test_rounding(self):
        for o,e in rows:
            for delta in product((-1,1), repeat=3):
                ends = [2*x+d for x,d in zip(e,delta)]
                for i,j in [(2,0),(1,0),(2,1)]:
                    self.assertEqual(relative(o,e,i,j)>1, relative(o,ends,i,j)>1)

    def test_minimum(self):
        costs = []
        for o,e in rows:
            n = erase(o,e,2,0)
            costs.append(n)
            self.assertLessEqual((o[2]-n)*e[0],o[0]*e[2])
            self.assertGreater((o[2]-n+1)*e[0],o[0]*e[2])
        self.assertEqual(sum(costs),277)
        self.assertGreater(sum(sorted(costs)[:2]),34)

    def test_margins(self):
        for n,k in product(range(10),repeat=2):
            valid = [x for x in range(10) if min(n-x,k-x,9-n-k+x)>=0]
            self.assertEqual(bounds(n,k,9),(min(valid),max(valid)))
