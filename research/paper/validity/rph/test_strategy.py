import unittest
from strategy import Pathways,OZ,assigned,summary,mh,P535,pool


class Strategy(unittest.TestCase):
    def test_bounds(self):
        self.assertEqual(list(OZ.compatible()),list(range(56,63)))
        self.assertEqual(list(Pathways(4,()).compatible()),list(range(5)))
        self.assertEqual(list(Pathways(4,((4,2),)).compatible()),[2])
        with self.assertRaises(ValueError):
            Pathways(4,((2,1),(3,2)))
        with self.assertRaises(ValueError):
            assigned(45)

    def test_original(self):
        self.assertAlmostEqual(summary(*pool(P535)[:2])[0],1.01,places=2)
        self.assertLess(summary(*mh([(65,111,45,109)]))[2],1)
        for y in OZ.compatible():
            rr,lo,hi,p=summary(*mh([(65,111,y,109)]))
            self.assertTrue(rr<1<hi)
            self.assertEqual(sum(r[3] for r in assigned(y)),1117)
            self.assertEqual(sum(r[1] for r in assigned(y)),1131)

    def test_accounting(self):
        from strategy import contributions,F3
        from math import exp
        for y in OZ.compatible():
            shifts=contributions(y)
            self.assertEqual(set(shifts),{'STAR','O19','Y21'})
            self.assertAlmostEqual(sum(shifts.values()),
                exp(mh(assigned(y))[0])-exp(mh(F3.values())[0]))
            lo,hi=summary(*mh(assigned(y)))[1:3]
            self.assertTrue(lo<1<hi)
