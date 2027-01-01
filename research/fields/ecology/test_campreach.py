from itertools import combinations
import unittest
from campreach import at,profile,threshold,outside_bounds,capacities,span


class Network(unittest.TestCase):
    def test_tied_merges_and_isolates(self):
        edges=[(9,0,1),(4,1,2),(4,2,3),(4,0,3)]
        for order in [edges,edges[:1]+edges[:0:-1]]:
            p=profile(5,order)
            self.assertEqual(at(p,4),(4,6))
            self.assertEqual(at(p,5),(2,1))
            self.assertEqual(at(p,10),(1,0))
            self.assertEqual(threshold(p,3),4)
            self.assertEqual(at(profile(5,order,(1,3)),4),(1,0))

    def test_pair_bounds_cover_every_assignment(self):
        edges=[(x,0,1) for x in [9,7,5,5,2,1]]
        for cut in (1,5,6,12):
            for subset in combinations(edges,3):
                lo,hi=outside_bounds(edges,cut,3,sum(w for w,a,b in subset))
                self.assertTrue(lo<=sum(w>=cut for w,a,b in subset)<=hi)

    def test_capacity(self):
        n,c=capacities(6,3,4)
        self.assertEqual((n,c),(1,[3,5,6]))
        self.assertEqual(span(5,c),2)
        self.assertEqual(span(6,c),3)
