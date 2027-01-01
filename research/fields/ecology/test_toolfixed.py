import unittest
from fractions import Fraction
from toolfixed import bounds, pearson, TOTAL, ASKED


class Fixed(unittest.TestCase):
    def test_capacity(self):
        for k in range(25):
            for x in range(25):
                feasible = [y for y in range(k+1) if 0<=x-y<=24-k]
                self.assertEqual(bounds([x],k),(min(feasible),max(feasible)))
        self.assertEqual(bounds(ASKED,12),(29,69))
        self.assertEqual(bounds(TOTAL,4),(14,24))

    def test_residuals(self):
        a = (14,95,13)
        for b in [(10,98,22),(22,98,10)]:
            chi = 0
            for row in (a,b):
                for i,x in enumerate(row):
                    expected = Fraction(sum(row)*(a[i]+b[i]),252)
                    chi += (x-expected)**2/expected
            self.assertEqual(chi,pearson(a,b))

    def test_pair_labels(self):
        for counts in [TOTAL,ASKED]:
            for k in range(25):
                self.assertEqual(bounds(counts,k),bounds(counts[1::2]+counts[::2],k))

    def test_signed_ranks(self):
        from itertools import product
        from toolfixed import possible, requested
        fits = []
        for v in product(*(range(n-12,13) for n in TOTAL)):
            ds = sorted((2*y-x for y,x in zip(v,TOTAL) if 2*y!=x),key=abs)
            ranks = [sum(j for j,z in enumerate(ds,1) if abs(z)==abs(d)) /
                     sum(abs(z)==abs(d) for z in ds) for d in ds]
            positive = sum(r for r,d in zip(ranks,ds) if d>0)
            z = (positive-5)/(sum(r*r for r in ranks)/4)**.5
            if round(abs(z),2)==1.13:
                fits.append(v)
                lo,hi = requested(v)
                self.assertTrue(29<=lo<=hi<=69)
        self.assertEqual(fits,list(possible()))
        self.assertEqual(len(fits),30)
