import os
import unittest
from soqtrade import read,ratio,simulate,transmission,np,Path


class Trade(unittest.TestCase):
    def test_denominator(self):
        _,_,_,s4=read(Path(os.environ['SOQTRADE_DIR']))
        for row in s4.values():
            a,b,c,sa,sb,sc,_=row
            r,l,h=ratio(row)
            self.assertAlmostEqual(r,c/(1-a))
            self.assertLess(l,0)
            for x in [l,h]:
                var=sc**2+x*x*sa**2-x*(sa**2+sc**2-sb**2)
                self.assertAlmostEqual((c-x*(b+c))**2,1.96**2*var)

    def test_equal_expected_flow(self):
        for v in [1,10,100]:
            f=1-.99**(1/(20*v))
            self.assertAlmostEqual(transmission(v,f,20),.01)

    def test_stochastic(self):
        m,absent,skill=simulate(10,0,np.random.default_rng(8),n=20000)
        self.assertAlmostEqual(m,.01,delta=.0005)
        self.assertGreater(absent,0)
        self.assertAlmostEqual(skill,transmission(10,.002,20),delta=.015)
