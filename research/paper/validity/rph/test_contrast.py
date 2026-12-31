import unittest
from fractions import Fraction as F
from contrast import Arm,TRIALS,difference,margin


class Contrasts(unittest.TestCase):
    def test_decompose(self):
        for f,c,s in TRIALS.values():
            self.assertEqual(difference(s,f),tuple(a+b for a,b in
                zip(difference(s,c),difference(c,f),strict=True)))
            for arm in (f,c,s):
                _,test,total,conditional=arm.rates()
                self.assertEqual(test*conditional,total)
        with self.assertRaises(ValueError):
            Arm(1,1,1,2)

    def test_interval(self):
        complete,fail,lo,hi=margin((2729,2981,3099),(2356,2726,2896))
        self.assertTrue(0<lo<complete<fail<hi)
        self.assertEqual(lo,F(2729,3099)-F(2526,2896))
        with self.assertRaises(ValueError):
            margin((1,0,3),(1,1,1))
