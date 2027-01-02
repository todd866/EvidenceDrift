import math
import os
from pathlib import Path
import unittest
import numpy as np
from dhrastore import samples, gap, volume, overlap


class Dhra(unittest.TestCase):
    def test_dates(self):
        p,q=samples(Path(os.environ["DHRACURVE"]))
        for a,b in [(0,0),(100,0),(0,100)]:
            x,w=gap(p,q,a,b)
            cdf=np.r_[0,q.cumsum()]
            i=np.arange(len(p))-a+b
            direct=p@(cdf[np.clip(i+1,0,len(q))]-cdf[np.clip(i-50,0,len(q))])
            self.assertAlmostEqual(direct,w[(x>=0)&(x<=50)].sum(),12)
            self.assertAlmostEqual(w.sum(),1.)

    def test_storage(self):
        for d in [2.,2.4,2.8]:
            r=d/2
            x=np.linspace(-r,r,200001)
            for h in [.2,.4,.6]:
                depth=np.maximum(0,h-(x+r)*math.tan(math.radians(7)))
                ref=np.trapezoid(2*np.sqrt(r*r-x*x)*depth,x)
                self.assertAlmostEqual(ref,volume(d,h),6)

    def test_overlap(self):
        starts=np.random.default_rng(42).uniform(0,115,(250000,4))
        any_pair=(np.diff(np.sort(starts,axis=1),axis=1)<10).any(axis=1)
        use=np.ones(len(starts),bool)
        for j in range(3):
            if j:
                use &= abs(starts[:,2*j-2]-starts[:,2*j-1])>=10
            self.assertAlmostEqual(any_pair[use].mean(),overlap(125,10,pairs=j),delta=.005)
        self.assertEqual(overlap(125,32),1.)
