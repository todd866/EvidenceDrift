from unittest import TestCase
from math import comb
from whalers import scan


class Whalers(TestCase):
    def setUp(self):
        self.rows = [dict(year=y,hit=h,grade=g) for y,n,k in
                     [(1985,6,3),(1986,2,2),(1989,4,0),(1990,1,0),(2016,3,0),(2019,3,0)]
                     for h,g in [(i<k,'same') for i in range(n)]]

    def test_tail(self):
        # To hit 55 at any split, put all five in first 8 or last 7.
        expected = 55,comb(8,5)+comb(7,5),comb(19,5)
        self.assertEqual(scan(self.rows),expected)
        self.assertEqual(scan(self.rows,True),expected)
        self.assertEqual(scan(self.rows[::-1]),expected)

    def test_strata(self):
        for a in self.rows:
            a['grade'] = a['hit']
        self.assertEqual(scan(self.rows,True),(55,1,1))
