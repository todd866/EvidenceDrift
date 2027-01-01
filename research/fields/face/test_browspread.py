from pathlib import Path
import unittest
import numpy as np
from browspread import bounds, score, grid


class Spread(unittest.TestCase):
    def test_direct(self):
        rng = np.random.default_rng(42)
        F = rng.normal(size=(6,3))
        K = F@F.T+np.eye(6)
        H = K+np.diag(np.arange(6))
        C = F.T@np.linalg.solve(K,F)
        D = C-F.T@np.linalg.solve(H,F)
        for p in rng.dirichlet(np.ones(3),30):
            f = F@p
            self.assertAlmostEqual(score(C,D,p),1-f@np.linalg.solve(H,f)/(f@np.linalg.solve(K,f)))

    def test_continuous(self):
        # Denominator one on simplex. Sum of squares is smallest at the
        # mean and largest on pure contacts. Mean falls between grid points.
        p = np.array([.253,.437,.310])
        lo,e,hi,h = bounds(np.ones((3,3)),np.eye(3),p,grid(10))
        self.assertLess(lo-e,p@p)
        self.assertGreater(lo,p@p)
        self.assertAlmostEqual(hi,1.)
        self.assertLess(h,1e-8)

    def test_subset(self):
        P,T = grid(100)
        self.assertEqual((len(P),len(T)),(5151,10000))
        np.testing.assert_allclose(P.sum(1),1)
        self.assertTrue((P>=0).all())
        area = np.linalg.det(P[T])
        np.testing.assert_allclose(abs(area),.0001)

    def test_prior_and_extrema(self):
        rows = np.loadtxt(Path(__file__).with_name('browspread.txt'),skiprows=1)
        self.assertEqual(rows.shape,(32,11))
        for _,_,m,s,t,lo,e,hi,h,_,_ in rows:
            self.assertLessEqual(lo,min(s,t)+1e-5)
            self.assertGreaterEqual(hi,max(s,t)-1e-5)
            self.assertLess(max(e,h),.0011)
        np.testing.assert_allclose(rows[-8:][2::4,3],[-.22814,-.16356],atol=.00005)
        for row in rows[-8:][1::4]:
            self.assertTrue(row[3]<0<row[4] and row[9]<0<row[10])
