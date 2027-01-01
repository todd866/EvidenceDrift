import unittest
import numpy as np
from diverlinks import pairs, step, run


class Household(unittest.TestCase):
    def test_pair_enumeration(self):
        g = np.array([[.2,.3,.5],[.6,.3,.1]])
        q,m,a,b,s = .19,.35,.2,.65,.07
        share = [q,1-q]
        z = np.zeros((2,3))
        for i,j,k,l in np.ndindex(2,2,3,3):
            mass = share[i]*((1-m)*(i==j)+m*share[j])*g[i,k]*g[j,l]
            child = np.convolve([1-k/2,k/2],[1-l/2,l/2])
            for role in range(2):
                assigned = a*(role==i)+b*(role==j)+(1-a-b)*share[role]
                z[role] += mass*child*assigned*(1+s*k*(role==0))
        np.testing.assert_allclose(step(g,pairs(q,m,a,b),s),
                                   z/z.sum(axis=1,keepdims=True),rtol=1e-13)

    def test_margins(self):
        m = np.arange(101)/100
        for q in [.02,.1,.25]:
            w,v = pairs(q,m,0,1),pairs(q,m,1-m,0)
            np.testing.assert_allclose(w.sum(axis=-1),v.sum(axis=-1),atol=1e-14)
            np.testing.assert_allclose(w.sum(axis=-3),v.sum(axis=-3),atol=1e-14)
            for x in (w,v):
                np.testing.assert_allclose(x[:,0].sum(axis=(1,2)),q)
            np.testing.assert_allclose(v[:,0,:,0].sum(axis=-1)/q,q+(1-q)*(1-m)**2)

    def test_neutral_and_no_mixing(self):
        np.testing.assert_allclose(run(.1,.3,.2,.7,0),[.02]*3)
        np.testing.assert_allclose(run(.1,0,1,0),run(.1,0,0,1))

    def test_reversal(self):
        m = np.array([.01,.04])
        delta = run(.1,m,0,1)[2]-run(.1,m,1-m,0)[2]
        np.testing.assert_allclose(delta,[-.061196136,.139739144],atol=1e-9)
