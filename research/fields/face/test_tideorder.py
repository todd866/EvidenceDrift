import unittest
from math import exp
from tideorder import local,orders,history,share,stats,observed

class History(unittest.TestCase):
    def test_recombination(self):
        for x in [(.5,0,0,.5),(0,.5,.5,0),(.1,.2,.3,.4)]:
            p,w,_,d=stats(x)
            for r in [0,.01,.5]:
                y=local(x,0,0,r)
                self.assertAlmostEqual(sum(y),1)
                self.assertGreaterEqual(min(y),0)
                for a,b in zip(stats(y),(p,w,p*w+(1-r)*d,(1-r)*d)):
                    self.assertAlmostEqual(a,b)

    def test_no_flow(self):
        for k in orders:
            for r in [0,.5]:
                a,b=history(k,r,scale=0)
                for x,s,t in [(a,1.3,.9),(b,.8,-.6)]:
                    p,w,_,d=stats(x)
                    self.assertAlmostEqual(d,0)
                    self.assertAlmostEqual(p,1/(1+exp(-s)))
                    self.assertAlmostEqual(w,1/(1+exp(-t)))

    def test_recovery(self):
        a,b=history('PEW')
        self.assertTrue(.674954<=stats(a)[1]<=.674956)
        self.assertTrue(.410011<=stats(b)[1]<=.410013)
        self.assertLess(stats(observed(a,b,.34))[1],.5)
        self.assertGreater(stats(observed(a,b,.35))[1],.5)
        self.assertAlmostEqual(stats(observed(a,b,1))[1],stats(share(a,b,.6))[1])

    def test_mixture(self):
        for k in orders:
            a,b=history(k)
            p,w,_,d=stats(a)
            q,v,_,e=stats(b)
            self.assertAlmostEqual(stats(share(a,b,.6))[3],.6*d+.4*e+.24*(p-q)*(w-v))
        for i,j in zip(stats(share(*history('WPE'),.6))[:2],stats(share(*history('EWP'),.6))[:2]):
            self.assertAlmostEqual(i,j)
