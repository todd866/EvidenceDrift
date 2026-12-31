import unittest
from beads import Q, contrast, manova, tail


class Beads(unittest.TestCase):
    def test_weight(self):
        e = [('x',Q(6)),('y',Q(8)),('y',Q(10))]
        s = [('z',Q(3))]
        self.assertEqual(contrast(e,s,1),Q(9,2))
        self.assertEqual(contrast(e,s,2),5)

    def test_tail(self):
        self.assertEqual(tail(list(map(Q,[1,2,3,4])),2),(2,6))
        self.assertEqual(tail([Q(1)]*7,4),(35,35))

    def test_pillai(self):
        # Four points around each centre give within matrix 4I.
        a = [('x',Q(x),Q(y)) for x,y in [(1,0),(-1,0),(0,1),(0,-1)]]
        b = [('y',x+2,y) for _,x,y in a]
        v,f,p = manova(a,b)
        self.assertEqual((v,f),(Q(2,3),5))
        self.assertAlmostEqual(p,3**(-2.5))
        self.assertEqual(manova(b,a),(v,f,p))
