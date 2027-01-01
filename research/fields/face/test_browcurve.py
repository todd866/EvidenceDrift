import os
import unittest
from fractions import Fraction
from scipy.stats import weibull_min, CensoredData
from browcurve import read, fit, chart, km, pymupdf, err


class Reconcile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.path = os.environ['DISSERTATION']
        cls.events = sorted(r[2] for r in read(cls.path) if len(r)==3)
        cls.c = [2266,2924,5236,5402,5934,7613]

    def test_event_steps(self):
        for c in [[],self.c]:
            risks = km(self.events,c)
            self.assertEqual(risks[13 if c else 10],Fraction(1,2))
            self.assertEqual(risks[-1],Fraction(43,52) if c else 1)

    def test_independent_likelihood(self):
        for c in [[],self.c]:
            k,lam = fit(self.events,c)
            shape,_,scale = weibull_min.fit(CensoredData(uncensored=self.events,right=c),floc=0)
            self.assertAlmostEqual(k,shape,places=5)
            self.assertAlmostEqual(1/lam,scale,places=2)

    def test_vector_geometry(self):
        with pymupdf.open(self.path) as pdf:
            for i,c in [(113,self.c),(114,[])]:
                jumps,line,extra = chart(pdf[i])
                self.assertEqual(extra,[2264,2924] if c else [])
                self.assertTrue(all(abs(x-y)<5 for (x,_),y in zip(jumps,self.events,strict=True)))
                self.assertTrue(all(abs(x-100*j)<6 for j,(x,_) in enumerate(line,1)))
                self.assertLess(err(line,*fit(self.events,c)),.25)
                if c:
                    self.assertGreater(err(line,1.79,.00033),8)
