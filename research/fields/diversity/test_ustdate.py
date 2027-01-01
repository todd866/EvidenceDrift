import unittest
from ustdate import count,weight,score,np
class Fits(unittest.TestCase):
    def test_inversion(self):
        for r in [103.69,118.34]:
            for n in [111,140]:
                self.assertEqual(count(round(n*(np.log(r)-1),2),r),n)
                for add in (0,20,80):
                    y,o=21.8+add,206+add
                    w=weight(r,y,o)
                    self.assertTrue(0<w<1)
                    self.assertAlmostEqual(w/y+(1-w)/o,1/r)
    def test_density(self):
        x=np.array([[.002,.007,.013]])
        a=.1*22*np.exp(-22*x)+.9*206*np.exp(-206*x)
        r=1/x.mean()
        b=r*np.exp(-r*x)
        self.assertAlmostEqual(score(x,.1,22,206)[0],2*np.log(a/b).sum())
    def test_same_rate(self):
        x=np.array([[.01,.01]])
        self.assertAlmostEqual(score(x,.3,100,100)[0],0)
