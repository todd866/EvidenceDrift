from unittest import TestCase
from climate import wins,pvalue
from itertools import product


class Climate(TestCase):
    def test_tied(self):
        self.assertEqual(wins(1,1),1)
        self.assertEqual(wins(1,2),0)
        self.assertEqual(wins(2,1),2)
        self.assertEqual(pvalue(2,[1,1,2,2],2,2),1)

    def test_extremes(self):
        east = [[0,2],[1,3],[2]]
        north = [[1,2],[0,3]]
        def score(a,b):
            return sum(wins(x,y) for x in a for y in b)
        totals = [score(a,b) for a,b in product(product(*east),product(*north))]
        for f,h in [(min,max),(max,min)]:
            self.assertEqual(f(totals),score(list(map(f,east)),list(map(h,north))))
