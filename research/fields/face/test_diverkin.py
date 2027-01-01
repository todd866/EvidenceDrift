import unittest
import numpy as np
from diverkin import run, freq, step


class Transmission(unittest.TestCase):
    def test_explicit_parent_pairs(self):
        # Independent enumeration of 36 pairs, then child assignment.
        g = np.array([[.4,.1,.5],[.6,.3,.1]])
        h,m,s,q = .83,.17,.12,.19
        shares = np.array([q,1-q])
        w = g * [[1,1+s,1+2*s],[1,1,1]]
        w /= w.sum(axis=1,keepdims=True)
        births = np.zeros_like(g)
        for i,j,k,l in np.ndindex(2,2,3,3):
            mass = shares[i]*w[i,k]*((1-m)*(i==j)+m*shares[j])*w[j,l]
            child = np.convolve([1-k/2,k/2],[1-l/2,l/2])
            for t in range(2):
                births[t] += mass*(h*(t==i)+(1-h)*shares[t])*child
        out = step(g,h,m,s,q)
        np.testing.assert_allclose(out,births/shares[:,None],rtol=1e-13)
        x,y = map(freq,out)
        self.assertAlmostEqual(x-y,h*(1-m/2)*(freq(w[0])-freq(w[1])))
        mu = 2*freq(g[0])
        gain = s*(g[0,1]+4*g[0,2]-mu**2)/(2*(1+s*mu))
        self.assertAlmostEqual(q*(x-freq(g[0]))+(1-q)*(y-freq(g[1])),q*gain)

    def test_neutral_and_isolation(self):
        np.testing.assert_allclose(run([(616,.999,.005)],s=0),[.02]*3)
        x,y,p = run([(616,1,0)])
        self.assertAlmostEqual(y,.02)
        self.assertLessEqual(p,.118000001)

    def test_order(self):
        a,b = (308,.999,.005),(308,.8,.4)
        self.assertAlmostEqual(run([a,b])[2],.495868353)
        self.assertAlmostEqual(run([b,a])[2],.244744309)
