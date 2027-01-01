import unittest
from aasource import aquatic, fixed_land

class Mixing(unittest.TestCase):
    def test_grid(self):
        for d in (3.1,3.3,3.8):
            for q in (3,4):
                for r in (0,.25,.5):
                    a=fixed_land(d,r,q)
                    m=r*(1-a)
                    self.assertAlmostEqual(a,aquatic(d,m,q))
                    self.assertAlmostEqual(d,-.8*(1-a-m)+6.8*m+(18.6 if q==3 else 26.2)*a)
    def test_edge(self):
        self.assertAlmostEqual(aquatic(3.8,.35),.10)
        self.assertLess(aquatic(3.9,.37),.10)
        self.assertGreater(aquatic(3,.2),.10)
    def test_no_fish(self):
        for d in (3.1,3.3,3.8):
            self.assertAlmostEqual(aquatic(d,(d+.8)/7.6),0)
