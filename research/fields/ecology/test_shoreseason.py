from unittest import TestCase
from fractions import Fraction as F
from shoreseason import allocations, endpoint, bounds, reverse, totals, variants


A = ((1,1,4,0),(1,0,4,0))
B = ((5,2,3,7),(2,1,0,2))


class Seasons(TestCase):
    def test_tables(self):
        cases = list(allocations(A,B,2))
        self.assertEqual(len(cases),10)
        for a,b in cases:
            self.assertEqual(list(map(sum,a+b)),[6,7,15,5])
            self.assertEqual(list(map(sum,zip(*(a+b)))),[9,4,11,9])

    def test_extremes(self):
        for cap in (1,3,5,99):
            for rows in (A,B):
                options = totals(rows,cap)
                for j in range(4):
                    shares = [F(x[j],sum(x)) for x in options]
                    for high,fn in [(True,max),(False,min)]:
                        self.assertEqual(endpoint(rows,j,cap,high)[0],fn(shares))
        self.assertEqual(bounds([(A,B)],2,99)[0][0],F(1,15))
        self.assertEqual(bounds([(A,B)],3,99)[0][0],F(2,15))

    def test_joint(self):
        self.assertIsNone(next(reverse(A,B,2,4),None))
        a,b,x,y = next(reverse(A,B,2,5))
        self.assertEqual((x,y),((2,1,2,2),(2,2,3,2)))
        for cells,trips in [(a,((1,1,1,0),(1,0,1,2))),
                            (b,((1,1,3,1),(1,1,0,1)))]:
            for row,visits in zip(cells,trips):
                self.assertTrue(all(k<=n<=5*k for n,k in zip(row,visits)))
            self.assertEqual(tuple(map(sum,zip(*trips))),x if cells==a else y)

    def test_adjacent(self):
        options = list(variants(A,B,0,1))
        self.assertTrue(all(list(map(sum,a+b))==[6,5,17,5] for a,b in options))
        self.assertLess(bounds(options,2,99)[0][0],0)
        self.assertLess(bounds(options,3,99)[0][0],0)

    def test_spring(self):
        young = ((8,1,2,1),)
        for cap,lo in [(2,F(1,2)),(3,F(3,7)),(8,F(1,5))]:
            self.assertEqual(endpoint(young,0,cap,False)[0],lo)
