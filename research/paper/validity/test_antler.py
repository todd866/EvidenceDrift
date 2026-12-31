from antler import kappa,threshold,rd,F
from itertools import product
import unittest

class Antler(unittest.TestCase):
    def test_classification(self):
        for a,b,c,d in product(range(5),repeat=4):
            if (a+b)*(b+d)+(a+c)*(c+d)==0:continue
            self.assertEqual(kappa(a,b,c,d),F(2*(a*d-b*c),(a+b)*(b+d)+(a+c)*(c+d)))
            self.assertEqual(kappa(a,b,c,d),kappa(d,c,b,a))
        self.assertEqual(kappa(301,15,18,62),F(76,103))

    def test_reclassification(self):
        for i,j in product(range(9),range(10)):
            actual=next(k for k in range(136-i) if (135-i-k)*229<=(92-j)*232)
            self.assertEqual(threshold(135-i,232,92-j,229),actual)
        self.assertEqual(threshold(135,240,92,238),43)
        self.assertGreater(rd(115,240,92,238)[1],0)
        self.assertLess(rd(114,240,92,238)[1],0)
        self.assertAlmostEqual(rd(135,240,92,238)[2],-rd(92,238,135,240)[1])
