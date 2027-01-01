import unittest
from fractions import Fraction as Q
from jejupool import totals,feasible,weighted


class Pool(unittest.TestCase):
    def test_rounding(self):
        self.assertEqual(totals(51),[34])
        self.assertEqual(totals(57),[38])

    def test_by_other_count(self):
        for d in range(20,28):
            for cap in [Q(1),Q(1,10),Q(1,20)]:
                direct = {(Q(x,2*d),Q(y,2*(51-d))) for x in range(2*d+1)
                          for y in range(2*(51-d)+1) if x+y==34 and
                          abs(x*(51-d)-y*d)<=cap*2*d*(51-d)}
                self.assertEqual(direct,set(feasible(51,d,cap)))
                for a,b in direct:
                    self.assertEqual(weighted(a,b,Q(d,51)),Q(1,3))

    def test_sharp(self):
        pairs = [p for d in range(20,28) for p in feasible(51,d)]
        self.assertEqual(min(a-b for a,b in pairs if b<=Q(1,10)),Q(29,52)-Q(5,50))
