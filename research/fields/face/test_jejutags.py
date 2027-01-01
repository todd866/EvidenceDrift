from unittest import TestCase
from jejutags import Q,limits,reweight


class Tags(TestCase):
    def test_all_integer_tables(self):
        for n in range(2,15):
            for x in range(1,n):
                for y in range(1,n):
                    values = []
                    for k in range(min(x,y)+1):
                        a,b,c,d = k,x-k,y-k,n-x-y+k
                        if d>=0:
                            values.append(Q((a*d-b*c)**2,(a+b)*(a+c)*(b+d)*(c+d)))
                    self.assertEqual(limits(n,x,y),max(values))

    def test_sign(self):
        lo,hi = reweight(200,100,100,1.,.33)
        self.assertAlmostEqual(lo,.33)
        self.assertAlmostEqual(hi,.67)

    def test_marginal(self):
        for r in [None,.5,1.]:
            for v in reweight(100,10,10,r,.1):
                self.assertAlmostEqual(v,.1)
        self.assertEqual(reweight(100,10,0,None,.33),(0.,0.))

    def test_unreported(self):
        self.assertEqual(limits(10,4,0),None)
        a,b = reweight(100,20,10,None,.4)
        self.assertAlmostEqual(a,.075)
        self.assertAlmostEqual(b,.2)
