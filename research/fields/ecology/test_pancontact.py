import unittest
from pancontact import split, match


class Contact(unittest.TestCase):
    def test_equal_fractions(self):
        *_,gap,within,mix = split([(8,2,8,2),(2,8,0,0)])
        self.assertAlmostEqual(within,0)
        self.assertAlmostEqual(mix,.6)
        self.assertAlmostEqual(gap,.6)

    def test_reversal(self):
        *_,gap,within,mix = split([(90,10,9,0),(10,90,10,81)])
        self.assertAlmostEqual(gap,-.62)
        self.assertAlmostEqual(within,.1)
        self.assertAlmostEqual(mix,-.72)

    def test_exchange(self):
        x = ('ape',10,13,14,'M','F',6,2,0,1,'X','Y')
        y = ('ape',10,14,13,'F','M',3,1,0,1,'Y','X')
        self.assertEqual(list(match([y,x])),[(1,6,3,2,1)])
        self.assertEqual(split([(6,3,2,1),(0,5,0,3)])[:4],(6,3,2,1))
