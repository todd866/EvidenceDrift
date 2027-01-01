import unittest
from itertools import product
from divercoast import rows, totals, bounds, endpoints


class Margins(unittest.TestCase):
    def test_enumerate_small_tables(self):
        for j,l in product(range(7),repeat=2):
            for y in range(j+l+1):
                for u in range(j+l-y+1):
                    for missing in (True,False):
                        feasible = {(a,b) for a,b in product(range(l+1),range(j+1))
                                    if y<=a+b<=y+u*missing}
                        lo,hi = endpoints((j,l,y,u,j+l),missing)
                        self.assertIn(lo,feasible)
                        self.assertIn(hi,feasible)
                        for a,b in feasible:
                            self.assertTrue(lo[0]<=a<=hi[0] and hi[1]<=b<=lo[1])

    def test_contrast(self):
        a,b = bounds(rows[:2],True)[0]
        c,d = bounds(rows[2:4],True)[1]
        self.assertGreater(a*(c+d),c*(a+b))
        self.assertEqual(bounds(rows[:6],True),((159,2091),(2183,156)))

    def test_bookkeeping(self):
        self.assertEqual(totals(rows),(8851,2257,4355,1832,11108))
        # Independent older age sums by province.
        for (_,_,y,u,n),old in zip(rows,[248+23,92+31+2,34+16,5,43+11+1,
                                         347+147+42,2490+1323+66],strict=True):
            self.assertEqual(y+u+old,n)
