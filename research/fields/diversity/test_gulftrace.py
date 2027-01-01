from itertools import product
import unittest
from gulftrace import no_link, ceiling, max_sites, sparse


class Trace(unittest.TestCase):
    def test_enumerate(self):
        for one in [False, True]:
            for n in range(2, 8):
                out = 0
                for status in product([0,1],repeat=n):
                    pairs = sum((x or y) if one else (x and y)
                                for i,x in enumerate(status) for y in status[:i])
                    out += .3**sum(status)*.7**(n-sum(status))*.98**(pairs*5)
                self.assertAlmostEqual(out,sparse(n,.3,5,.02,0,one))
                if not one:
                    self.assertAlmostEqual(out,no_link(n,.3,5,.02))

    def test_boundaries(self):
        for one in [False,True]:
            for limit in [0,2]:
                n = max_sites(.0932,limit,one)
                self.assertGreaterEqual(sparse(n,.0932,100,.01,limit,one),.05)
                self.assertLess(sparse(n+1,.0932,100,.01,limit,one),.05)
        self.assertIsNone(ceiling(20,.0932,.01,0))
        self.assertEqual(ceiling(20,.0932,.01,.0001),123)
