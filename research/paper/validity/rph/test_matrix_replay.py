import unittest
from matrix_replay import F, K, T, rates, pairs, hit


class MatrixTests(unittest.TestCase):
    def test_anchors(self):
        self.assertEqual([(t,t+f,y,x+y,t+x) for t,x,f,y in K],
                         [(230,247,297,1161,1094),(225,249,586,1217,856)])
        self.assertEqual([(x,t+x,f,f+y,f+t) for t,x,f,y in T],
                         [(107,150,50,1037,93),(104,144,39,551,79)])
        self.assertTrue(hit(1,16,62) and hit(1,16,63))

    def test_reversals(self):
        for study in (K,T):
            p=F(study[0][0]+study[0][2],sum(study[0]))
            a,b=[rates(r,p) for r in study]
            self.assertEqual(a[1],a[2])
            self.assertLess((b[0]-a[0])*(b[1]-a[1]),0)
            self.assertLess((b[1]-F(1,20))*(a[1]-F(1,20)),0)
            self.assertLess(b[2],F(1,20))

    def test_repairs(self):
        self.assertFalse(pairs())
        self.assertFalse(pairs((1,'miss')))
        higher=pairs((1,'over'))
        lower=pairs((0,'miss'),(1,'miss'))
        self.assertEqual((len(higher),len(lower)),(20,21))
        def rate(row):
            return F(row[2],row[0]+row[2])
        self.assertTrue(all(rate(b)>rate(a) and F(b[1],sum(b[:2]))>=F(33,37)
                            for a,b in higher))
        self.assertTrue(all(rate(b)<rate(a) for a,b in lower))
        self.assertEqual({rate(b) for _,b in lower},{F(5,12),F(25,59)})
