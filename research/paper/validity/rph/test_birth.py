from unittest import TestCase
import numpy as np
from birth import trials, fit, relative, grid, system


class Birth(TestCase):
    def test_shared_arm(self):
        _,_,S,H = system({33:trials(187)[33]})
        self.assertAlmostEqual(S[1,0],1/186+1/235)
        self.assertEqual(H[1,0],.5)

    def test_direction(self):
        d = trials(188)
        b,C,t,q = fit(d,"DL")
        self.assertEqual(t,0)
        self.assertAlmostEqual(q,2.4954,places=4)
        self.assertAlmostEqual(np.exp(b[1]),69*51/(70*55))
        self.assertAlmostEqual(np.exp(b[5]),.5288,places=4)
        for a in d.values():
            a.reverse()
        br,Cr,_,_ = fit(d,"DL")
        np.testing.assert_allclose(b,br,atol=1e-10)
        np.testing.assert_allclose(C,Cr,atol=1e-10)

    def test_omit(self):
        d = trials(188)
        del d[33]
        b,C,_,_ = fit(d,"DL")
        self.assertTrue(np.isnan(b[2]))
        self.assertGreater(relative(b,C,5,0)[2],1)
        del d[37]
        self.assertTrue(np.isnan(fit(d,0)[0][5]))

    def test_grid(self):
        g = list(grid())
        self.assertEqual(len(g),240)
        self.assertTrue(all(x[0]<1 and x[-1]==5 for x in g))
        self.assertEqual(sum(x[2]<1 for x in g),144)
