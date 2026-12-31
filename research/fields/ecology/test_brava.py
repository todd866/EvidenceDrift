from fractions import Fraction as Q
import unittest
from brava import density, mass_ratio


class Brava(unittest.TestCase):
    def test_pool_before_division(self):
        rows = [(10,(4,3,2,1),2),(30,(6,4,1,3),3)]
        self.assertEqual(density(rows,[0,1],100),[25,Q(35,2),Q(15,2),10])
        self.assertEqual(mass_ratio(rows,[0,1]),2)

    def test_denominators(self):
        possible = [v for v in range(1,3001)
                    if round(Q(151000,v))==115 and round(Q(60000,v))==46]
        self.assertEqual(possible,list(range(1308,1319)))
        self.assertIn(1310,possible)
        self.assertNotIn(3000,possible)

    def test_reversal(self):
        mass = Q(3575,343)
        self.assertGreater(mass/Q(40437,21979),5)
        self.assertLess(mass/Q(285,24),1)
        self.assertGreater(mass/Q(40437,21979)/(Q(1087,420)/Q(434,840)),1)
