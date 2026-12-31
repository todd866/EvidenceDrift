from unittest import TestCase
from itertools import product
from pilots import DATA, Q, crew, reference, fit


class Pilots(TestCase):
    def test_slope(self):
        for rows in [DATA,DATA[:6]]:
            b,r,lo,hi = fit(rows)
            varied = [fit([(k,x,y+d) for (k,x,y),d in zip(rows,ds)])[0]
                      for ds in product((-1,1),repeat=len(rows))]
            self.assertAlmostEqual(lo,min(varied))
            self.assertAlmostEqual(hi,max(varied))

    def test_enum(self):
        rows = DATA[:4]
        low,_,high,_ = reference(rows)
        for ds in product((-1,0,1),repeat=4):
            actual = reference([(k,x,y+d) for (k,x,y),d in zip(rows,ds)])[1]
            self.assertLessEqual(low,actual)
            self.assertLessEqual(actual,high)

    def test_trips(self):
        for n in range(1,13):
            for j,p in enumerate([Q(1,4),Q(1,8)]):
                counts = [0,0]
                for seq in product((0,1),repeat=n):
                    k = sum(seq)
                    prob = p**k*(1-p)**(n-k)
                    for i in range(2):
                        if k>i:
                            counts[i] += prob/(2-j)
                self.assertEqual(tuple(counts),crew(n)[2*j:2*j+2])
