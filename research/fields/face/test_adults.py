from unittest import TestCase
from adults import F, high, threshold, mix, compare, ordinal
from itertools import product


class Roles(TestCase):
    def test_ranks(self):
        x = [(1,0,1,1,0),(0,0,1,0,0)]
        y = [(0,1,0,1,0),(1,0,0,0,0)]
        a = ordinal(x,y,F(3,4),F(1,2))
        left = [1,3,4]+[3]*9
        right = [2,4,1,1]
        self.assertEqual(a,F(sum(2*(i>j)+(i==j) for i in left for j in right),96))
        self.assertEqual(a+ordinal(y,x,F(1,2),F(3,4)),1)

    def test_cut(self):
        self.assertEqual(high([0,2,1,1,1],4),F(2,5))
        pair = [F(3,60),F(15,60)]
        self.assertEqual(threshold(pair,F(25,120)),F(19,24))
        self.assertEqual(mix(pair,F(3,4)),F(1,5))

    def test_small(self):
        events = list(product([0,1],repeat=6))
        a,b = compare(3,.5,.5)
        self.assertEqual(a,sum(sum(v[:3])>sum(v[3:]) for v in events)/64)
        self.assertEqual(b,sum(sum(v[:3])==sum(v[3:]) for v in events)/64)
