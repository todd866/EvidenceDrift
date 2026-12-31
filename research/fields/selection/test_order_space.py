import unittest
from itertools import product
from order_space import possible, choices, PAIR, SPLIT


class Checks(unittest.TestCase):
    def test_exact(self):
        scores = dict(a=[1,4],b=[2,4],c=[3,6],d=[0,5])
        brute = set()
        for xs in product(*scores.values()):
            if len(set(xs)) == len(xs):
                row = dict(zip(scores,xs))
                brute.add(tuple(sorted(scores,key=row.get,reverse=True)))
        self.assertEqual(set(possible(scores)),brute)

    def test_pair(self):
        common = ('des','306')
        f = {SPLIT[0]:1,SPLIT[1]:2,common:3}
        j = {PAIR:4,common:5}
        self.assertEqual({tuple(sorted(x)) for x,_ in choices(f,j,'des')},
                         {(1,2,3),(1,2,5),(3,4),(4,5)})


if __name__ == '__main__':
    unittest.main()
