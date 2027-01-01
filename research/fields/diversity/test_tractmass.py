import math
import unittest
from tractmass import C, L, mixture, simulate, totals


class Audit(unittest.TestCase):
    def test_integration(self):
        for s in (15000, L, 53210):
            step = C/100000
            xs = ((i+.5)*step for i in range(100000))
            partial = math.fsum(x*math.exp(-x/s)*step/s for x in xs)
            q = math.exp(-C/s)
            seen, script, full = totals(s)
            self.assertAlmostEqual((seen+partial/q)/full, 1, places=9)
            self.assertAlmostEqual((script-seen)/(full-seen), 1-q)

    def test_no_threshold(self):
        self.assertEqual(totals(L, 0), (L,L,L))

    def test_forward_mixture(self):
        a,b = 15000,60000
        w, full, tail = mixture(a,b)
        qa,qb = math.exp(-C/a), math.exp(-C/b)
        u = (w/qa)/(w/qa+(1-w)/qb)
        q = u*qa+(1-u)*qb
        self.assertAlmostEqual((u*a+(1-u)*b)/q,full)
        self.assertAlmostEqual((u*qa*a+(1-u)*qb*b)/q,L)
        self.assertAlmostEqual((u*qa**2+(1-u)*qb**2)/q,tail)
        self.assertGreater(full, 2*totals(L)[2])

    def test_draws(self):
        n,seen,truth = simulate(L)
        self.assertLess(abs(n/500000-math.exp(-C/L)),.002)
        self.assertLess(abs(seen/(C+L)-1),.01)
        self.assertLess(abs(truth/totals(L)[2]-1),.01)
