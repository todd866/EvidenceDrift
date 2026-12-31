import unittest
from itertools import product
from clinic_path import contrast, feasible


class PathTests(unittest.TestCase):
    def test_rounding(self):
        self.assertEqual(feasible([16,16,16],[62,63,62]),1)
        self.assertEqual(feasible([16,16,16],[62,64,62]),0)
        self.assertEqual(feasible([2000]*3,[500]*3),3)

    def test_enumerated_reach(self):
        for a,b,x,y in product(range(1,7),repeat=4):
            signs = [k*b-l*a for k in range(1,min(a,x)+1) for l in range(1,min(b,y)+1)]
            self.assertEqual(contrast((a,a,x),(b,b,y))[2:],
                             (min(signs)>0,max(signs)<0,min(signs)<0<max(signs)))

    def test_capped_allocations(self):
        from clinic_path_sensitivity import bounds
        for a, cap in product(range(1,5),range(1,5)):
            allocations = list(product(range(cap+1),repeat=a))
            for transfers, births in product(range(1,10), range(a+1)):
                reach = {sum(x>0 for x in row) for row in allocations if sum(row)==transfers}
                reach = {k for k in reach if k>=births}
                actual = bounds(a,transfers,births,cap)
                self.assertEqual(reach, set(range(actual[0],actual[1]+1)) if actual else set())
