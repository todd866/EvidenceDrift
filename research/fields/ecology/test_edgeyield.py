import unittest
from edgeyield import Piece,parts,slope,matched

def piece(m,e,b=1):
    return Piece(m,e,None,None,b)

class Geometry(unittest.TestCase):
    def test_scale(self):
        big=[piece(8,2),piece(64,4)]
        small=[piece(1,1),piece(8,2)]
        for x,y in zip(parts(small,big),(4,4,1)):
            self.assertAlmostEqual(x,y)
        self.assertAlmostEqual(slope([small,big]),1/3)

    def test_identity(self):
        a,b,c=parts([piece(3,8),piece(5,1)],[piece(11,5)])
        self.assertAlmostEqual(a,b*c)

    def test_match(self):
        a=[piece(100,10),piece(300,8,2)]
        b=[piece(105,5),piece(106,25),piece(300,8)]
        self.assertEqual(matched(a,b),(2,2,'1.414'))
        self.assertEqual(matched(a,b,True),(1,1,'2.000'))
        self.assertEqual(matched(a,b,restrict=True),(1,1,'2.000'))
        self.assertEqual(matched(a,[]),(0,0,'NA'))
