from itertools import product
from unittest import TestCase
from reserves import account, deviations, evaluate
from partners import carry


class Reserves(TestCase):
    def test_calendar(self):
        for seasonal in (True,False):
            row = deviations(list(range(60)),seasonal)
            self.assertEqual(sum(row[:36]),0)
            self.assertEqual(sum(row[36:]),36*24*30)

    def test_split(self):
        for row in product((-1,0,1),repeat=6):
            for lag in (0,1,3,6):
                a,b,c,left = account(row[:3],lag)
                d,e,f,end = account(row[3:],lag,3,left)
                self.assertEqual(account(row,lag),(a+d,b+e,c+f,end))
                self.assertEqual(sum(row)+a+d,b+e+sum(end.values()))
                self.assertEqual(c+f,carry(row,lag))

    def test_opening(self):
        row = [-2]+[0]*34+[2,-2]+[0]*23
        self.assertEqual(evaluate([row],1,1,1),(2,2,2,0))
        self.assertEqual(evaluate([row],0,1,1),(2,0,2,2))
        self.assertEqual(evaluate([row,[-x for x in row]],1,1,1),(0,0,0,0))
