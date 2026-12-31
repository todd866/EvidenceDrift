import unittest
from decimal import Decimal, ROUND_HALF_UP
from sahaba import recover, summary


class Sahaba(unittest.TestCase):
    def test_rounding(self):
        for n in range(1,140):
            for i in range(n+1):
                p = (Decimal(100*i)/n).quantize(Decimal("0.1"),rounding=ROUND_HALF_UP)
                self.assertEqual(recover(n,str(p)),i)

    def test_contradiction(self):
        with self.assertRaises(ValueError):
            recover(18,"44.5")

    def test_nested(self):
        rows = [("",[False,True,False,False,False,False,True,False]),
                ("",[False,False,True,True,False,False,True,False])]
        self.assertEqual(summary(rows,(1,2)),(2,2,2,2))
        self.assertEqual(summary(rows,(2,)),(2,1,2,1))
        self.assertEqual(summary(rows,(3,)),(1,1,0,0))
