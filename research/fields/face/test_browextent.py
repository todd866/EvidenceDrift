from unittest import TestCase
import numpy as np
from browcounts import read, counts, extrema
from browextent import ranks


class Extent(TestCase):
    def test_exact(self):
        for seed in range(10):
            trace = np.random.default_rng(seed).integers(0,7,(14,9))
            ever,together = ranks(trace)
            for x in range(8):
                self.assertEqual(counts(ever,x),np.any(trace>x,axis=0).sum())
                self.assertEqual(counts(together,x),(trace>x).sum(axis=1).max())
            brute = [counts(ever,x)-counts(together,x) for x in range(8)]
            self.assertEqual(extrema(together,ever),(min(brute),max(brute)))

    def test_order(self):
        rows = read('browextent.txt')
        self.assertEqual(len(rows),324)
        for (c,a,w,t,h,n,k),v in rows.items():
            self.assertEqual(len(v),n)
            self.assertTrue((np.diff(v)<=0).all())
            self.assertTrue((v>=0).all())
            other = rows[c,a,w,t,h,n,'ever']
            self.assertTrue((v<=other).all())
            self.assertEqual(v[0],other[0])

    def test_prior(self):
        rows = read('browextent.txt')
        for c,a,w,t,n,full,p95,avg,peak in np.loadtxt('browmatched.txt',skiprows=2):
            v = rows[c,a,w,t,.05,n,'ever']
            np.testing.assert_allclose([np.quantile(v,.95),v.mean(),v.max()],
                                       [p95,avg,peak],atol=5.1e-9,rtol=0)
        for a,site,w,t,h,*values in np.loadtxt('browangle.txt',skiprows=1):
            if h == .05 and site == 38:
                v = rows[0,a,w,t,h,32,'ever']
                np.testing.assert_allclose([np.quantile(v,.95),v.max()],
                                           [values[7],values[11]],atol=5.1e-9,rtol=0)

    def test_band(self):
        rows = read('browextent.txt')
        for h in (.05,.1):
            for w in range(3):
                def ranks_at(a,k):
                    return 100000*rows[640,a,w,0,h,25,k]
                self.assertGreaterEqual(ranks_at(0,'ever')[8],1201)
                self.assertLessEqual(ranks_at(3,'ever')[7],1169)
                self.assertLessEqual(ranks_at(0,'together')[4],1169)
                self.assertGreaterEqual(ranks_at(3,'together')[4],1201)
