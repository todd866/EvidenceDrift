import unittest
from fractions import Fraction as Q
from krmprey import bounds, chisq, possible, switch


class Klasies(unittest.TestCase):
    def test_denominators(self):
        for a in range(84):
            for b in range(84-a):
                c = 83-a-b
                self.assertLess(Q(160,1374-a), Q(128,957-b))
                self.assertLess(Q(128,957-b), Q(95,639-c))

    def test_missing(self):
        for low, n, used in [(53,1048,1032),(44,822,748)]:
            k = switch(low,n,383,2970)
            hits = [i for i in range(n-used+1) if Q(low+i,n) > Q(383,2970)]
            self.assertEqual(hits, list(range(k,n-used+1)))
            self.assertEqual(bool(hits), bounds(low,n,used)[1] > Q(383,2970))

    def test_pearson(self):
        for a,n,b,m in [(53,1032,383,2887), (349,2887,59,748)]:
            p = Q(a+b,n+m)
            expected = sum((x-r*q)**2/(r*q) for x,r,q in
                           [(a,n,p),(n-a,n,1-p),(b,m,p),(m-b,m,1-p)])
            self.assertEqual(chisq(a,n,b,m), expected)

    def test_plot(self):
        self.assertFalse(set(possible(234,15,16,2000)) & set(possible(277,20,21,2000)))
