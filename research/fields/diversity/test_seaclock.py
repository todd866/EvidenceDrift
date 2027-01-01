from seaclock import age,older,certificate
import numpy as np
import unittest

class Calibration(unittest.TestCase):
    def test_endpoints(self):
        a=np.arange(100.,201.)
        zero=a*0
        for f,centre in [(0,160),(1,120)]:
            p=age((a,zero,a+50,zero),160,4,f,0,-10,0)
            q=np.exp(-.5*((a-centre)/4)**2)
            np.testing.assert_allclose(p,q/q.sum(),atol=1e-13)
    def test_order(self):
        p=np.array([.1,.2,.3,.4])
        q=p[::-1]
        for lead in [0,1,2]:
            exact=sum(p[i]*q[j]*q[k] for i,j,k in np.ndindex(4,4,4)
                      if i>max(j,k)+lead)
            self.assertAlmostEqual(older(p,[q,q],lead),exact)
            t,f=certificate([p,p],[q,q],lead)
            brute=min(2*p[:i+1+lead].sum()+2*q[i+1:].sum() for i in range(4-lead))
            self.assertAlmostEqual(f,brute)
