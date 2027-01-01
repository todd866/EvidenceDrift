import unittest
from aasplit import ceiling,np

class Extremes(unittest.TestCase):
    def setUp(self):
        self.p=np.array([[-22.,8.],[-20.,12.]])
        self.m=np.array([[-21.,15.],[-19.,13.]])
    def test_free(self):
        self.assertAlmostEqual(ceiling(self.p,self.m,.5,.5,None),13.5)
        self.assertAlmostEqual(ceiling(self.p,self.m,.5,.5,None,-1),10.5)
    def test_line(self):
        self.assertAlmostEqual(ceiling(self.p,self.m,.5,.5,-20.5),13.5)
        self.assertAlmostEqual(ceiling(self.p,self.m,.5,.5,-20.5,-1),10.5)
        self.assertIsNone(ceiling(self.p,self.m,.5,.5,-18.))
    def test_aquatic_remainder(self):
        self.assertAlmostEqual(ceiling(self.p,self.m,.3,.2,-10.2),6.6)
