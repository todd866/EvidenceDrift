import os,unittest
import numpy as np
from ustsites import Panel,calls,dosage,ancestry

class Counts(unittest.TestCase):
    def test_pairs(self):
        rng=np.random.default_rng(140)
        pos=np.sort(rng.random(200)*.18)
        pos=np.r_[pos,4+pos]
        g=rng.integers(0,3,len(pos))
        panel=Panel(pos,os.environ['SITE_LIB'])
        out=np.zeros((4,10001))
        for i,x in enumerate(pos):
            for j in range(i+1,len(pos)):
                d=pos[j]-x
                if d>=.1:break
                out[:,int(d/.00001)]+=[1,g[i],g[j],g[i]*g[j]]
        np.testing.assert_array_equal(np.vstack([panel.n,panel.sums(g)]),out[:,19:10000])
    def test_covariance(self):
        rng=np.random.default_rng(777)
        pos=np.sort(rng.random(1600)*.11)
        g=rng.integers(0,3,len(pos))
        p=Panel(pos,os.environ['SITE_LIB'])
        v=p.cov(g)
        np.testing.assert_allclose(v,p.cov(2-g),atol=1e-14)
        i,j=np.where(((pos[None,:]-pos[:,None])/.00001).astype(int)==57)
        self.assertAlmostEqual(v[57-19],np.cov(g[i],g[j])[0,1])
    def test_calls(self):
        d=dosage([np.array([.1,.4]),np.array([.2,.3])],np.arange(5)/10)
        np.testing.assert_array_equal(d,[0,1,2,1,0])
        np.testing.assert_array_equal(calls(d,np.ones((2,5))*.5,1,0),d)
    def test_span(self):
        lens=np.array([.5,1.5,2.])
        edges,tracts=ancestry(np.random.default_rng(33),lens,22,206,.31)
        self.assertAlmostEqual(sum(tracts),sum((a[1::2]-a[::2]).sum() for a in edges))
        self.assertTrue(all((np.diff(a)>=0).all() for a in edges))
