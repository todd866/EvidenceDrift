from unittest import TestCase
from skullshare import project,audit,direction

class Sites(TestCase):
    def test_projection(self):
        for x,y,z in ((.44,.58,.78),(.46,.58,.80),(.31,.4,.64)):
            a,b,r,g=project(x,y,z)
            self.assertAlmostEqual(a+b*z,x)
            self.assertAlmostEqual(b+a*z,y)
            self.assertAlmostEqual(g,(x-y*z)**2/(1-z**2))
            self.assertAlmostEqual(project(y,x,z)[2],r)
    def test_redundant(self):
        self.assertAlmostEqual(project(.4,.5,.8)[3],0)
    def test_allele(self):
        x=['rs1']*7+['-.01','.5','.02','.01**']+['-.04','.005']*4
        self.assertTrue(direction(x))
        self.assertEqual(len(audit([x],.05)[3][1]),1)
        self.assertEqual(len(audit([x],.005)[3][0]),0)
