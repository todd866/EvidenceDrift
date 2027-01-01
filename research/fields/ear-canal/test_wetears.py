from wetears import rates, rho
import unittest

class EarChecks(unittest.TestCase):
    def test_denominators(self):
        names=['Enseada I','Rio Comprido']
        self.assertEqual(rates(names,0),[0,14/24])
        self.assertEqual(rates(names,2),[0,17/31])
    def test_ranks(self):
        self.assertAlmostEqual(rho([5,5,7],[1,1,0]),-1)
        self.assertAlmostEqual(rho([1,4,9],[3,7,5]),.5)
