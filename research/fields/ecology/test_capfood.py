import unittest
from itertools import product
from capfood import outcomes, differences, FOLLOWS, CALLS, OUTCOMES, F


class Bounds(unittest.TestCase):
    def test_totals(self):
        self.assertEqual(list(map(sum,zip(*FOLLOWS))),[17,129,260,93])
        self.assertEqual([sum(row)-n for row,n in zip(FOLLOWS,CALLS)],[133,231,110])
        self.assertEqual(sum(CALLS),25)

    def test_outcomes(self):
        tables = set(outcomes())
        self.assertEqual(len(tables),532)
        for t in tables:
            self.assertEqual(tuple(map(sum,t)),CALLS)
            self.assertEqual(tuple(map(sum,zip(*t))),OUTCOMES)
            self.assertGreaterEqual(min(map(min,t)),0)
        for k,total in ((3,10),(1,4),(2,7)):
            self.assertEqual({sum(t[0][:k]) for t in tables},set(range(total+1)))

    def test_quantity(self):
        # Direct loops over the two common bands, retaining feasible residuals.
        check = set()
        for b,c,d,e in product(range(15), range(15), range(3), range(3)):
            if 2 <= b+c <= 14 and d+e <= 2:
                diff = (71*(F(b,58)-F(d,13))+143*(F(c,77)-F(e,66)))/214
                check.add((diff,(14-b-c,b,c,0),(0,d,e,2-d-e)))
        self.assertEqual(check,set(differences()))
        self.assertEqual(len(check),702)
        self.assertEqual(min(a[0] for diff,a,_ in check if diff<=0),6)
