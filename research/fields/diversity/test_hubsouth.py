import os
import unittest
import numpy as np
from hubsouth import Path,adjust,load,tie,corr


class SouthernCoverage(unittest.TestCase):
    def test_tie(self):
        x=np.array([[1.,2.,4.,8.],[2.,4.,5.,1.]])
        y=np.array([.5,.9,.8,.6])
        y[-1]=tie(x,y)
        a,b=corr(x,y)
        self.assertAlmostEqual(a,b)
        y[-1]+=.00001
        a,b=corr(x,y)
        self.assertGreater(a,b)

    def test_remove(self):
        x=np.array([[.4,.6],[.51,.49]])
        r=np.array([.5,.52])
        m=np.array([.1,.2])
        np.testing.assert_allclose(adjust(x*(1-m[:,None])+m[:,None]*r,m,r),x)
        with self.assertRaises(ValueError):
            adjust(x,np.ones(2),r)

    def test_panel(self):
        points,_,m,v=load(Path(os.environ['HUB_DIR']))
        b,w,k=v['raw']
        self.assertEqual(sum((w>.75)&(m<=.08)),84)
        self.assertEqual(sum((points[:,0]>0)&(points[:,1]<30.415278)),0)
        np.testing.assert_allclose(k,v['Gumuz'][2],atol=1e-10,rtol=0)
        np.testing.assert_allclose(w/(1-m),v['Gumuz'][1],atol=1e-10,rtol=0)
