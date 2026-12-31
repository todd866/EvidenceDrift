import unittest
from nordic import ci,fits
from itertools import product


class NordicTests(unittest.TestCase):
    def test_boundary(self):
        for n in range(1,100):
            self.assertEqual(ci(0,n,'wilson')[1]<20,n>=16)
        self.assertFalse(fits((),ci(0,9,'wilson')))
        self.assertTrue(fits((0,4.3),ci(1,68,'wald')))
        self.assertFalse(fits((0,4.3),ci(1,68,'wilson')))
        self.assertTrue(ci(4,8,'wald')[0]<20<ci(4,8,'wilson')[0])

    def test_replay(self):
        full=[(b,s) for b,s in product(range(256),range(3))]
        self.assertTrue(all((1462-b)/(1802-b-s)>.7745 for b,s in full))
        self.assertEqual([s for s in range(10) if round(100*s/384,1)==2.1
                          and round(100*1138/(1802-324-s),1)==77.4],[8])
        self.assertEqual((333-76,324-(76-7)),(257,255))
