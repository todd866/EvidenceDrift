from unittest import TestCase
from swimchange import changes,interval,tipping

class Growth(TestCase):
    def test_missing(self):
        for x in (0,1,7):
            y=tipping(128,106,116,80,4.5,2.4,x)
            self.assertAlmostEqual((116*4.5+12*x)/128,(80*2.4+26*y)/106)
        self.assertGreater(tipping(128,106,116,80,4.45,2.45),8.90)
    def test_interval(self):
        a,b,c=interval(-13.2,10.6)
        self.assertAlmostEqual((b+c)/2,a)
        self.assertAlmostEqual(c-a,2*1.96*10.6)
    def test_order(self):
        self.assertEqual(changes(' '.join(f'{x:.3f}±0.11' for x in [1,2,3,1.1,2.3,2.9])),
                         (100,300,-100,200,200))
