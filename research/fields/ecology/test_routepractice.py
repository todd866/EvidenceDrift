from itertools import product
import unittest
from routepractice import possible,combine,lower


class Routes(unittest.TestCase):
    def test_rounding(self):
        for n in [1,21,59,80,500,2000]:
            for x in [0,22,178,393,1000]:
                self.assertEqual(list(possible(x,n)),
                    [i for i in range(n+1) if abs(2000*i-2*x*n)<=n])

    def test_allocation(self):
        groups=[[(2,1,7,0),(2,1,9,1),(3,2,7,3)],[(1,1,1,0),(2,2,4,0)]]
        for n,cost in combine(groups,5).items():
            self.assertEqual(cost,min(sum(max(0,t-j) for _,t,_,j in choice)
                for choice in product(*groups) if sum(r[0] for r in choice)==n))

    def test_endpoint(self):
        self.assertTrue(.478<lower(393,178,22)<.479)
        self.assertEqual(lower(483,106,89),0)
