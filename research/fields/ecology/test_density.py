import unittest
import pandas as pd
from density import describe, paired


class Density(unittest.TestCase):
    def setUp(self):
        self.t = pd.DataFrame(dict(B006=[10,30,20,20],B007=[1,3,10,20],
            density=[10,10,2,1],region=[1,1,1,2],km=[0,25,26,50],
            special=[False,True,True,False]))

    def test_weights(self):
        x = describe(self.t,25)
        self.assertEqual(x,[2,4/34,.5,10/1.5,7.5,.5,.5,.75,.5])

    def test_support(self):
        self.assertEqual(list(paired(self.t,["region"])),[[2,1,5.,-.25]])

    def test_total_weights(self):
        self.assertEqual(206822.5+368750,1151145/2)
        self.assertTrue(3.02 < (575572.5-142954.5)/142954.5 < 3.03)
