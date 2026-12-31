import itertools
import unittest
from fractions import Fraction as F
from audit_budget import hit,distribution,exposure
from calibration import tick,validate
from opportunities import conditional


class Audit(unittest.TestCase):
    def test_sampling(self):
        for n in range(1,8):
            for k in range(n+1):
                for b in range(n+2):
                    samples=list(itertools.combinations([True]*k+[False]*(n-k),min(n,b)))
                    self.assertEqual(hit(n,k,b),F(sum(map(any,samples)),len(samples)))

    def test_clustering(self):
        data={'one':[[True,True,False],[False]]}
        self.assertEqual(exposure(data,1,True)[0],F(1,2))
        self.assertEqual(exposure(data,2,False)[0],F(5,6))
        self.assertEqual(distribution([F(1,3),F(1,2)]),[F(1,3),F(1,2),F(1,6)])

    def test_batch(self):
        self.assertEqual(conditional([[(1,0),(2,0),(3,1)],[(4,1)]]),(7,6,2/3))

    def test_grader(self):
        self.assertEqual(tick(1,16),63)
        case=[dict(table=dict(id='x',rows=[[1,6.3]]))]
        self.assertEqual(validate(case,[dict(id='x',wrong=[])]),{'x':[]})
        for ids in [[0],[2],[True],[1,1]]:
            with self.assertRaises(ValueError):
                validate(case,[dict(id='x',wrong=ids)])

    def test_pearson(self):
        from swe_capture import pearson
        self.assertEqual(pearson(4,8,10,20),(0,1))
        self.assertEqual([round(t,3) for t in pearson(82,6168,120,9389)],[.366,.545])

    def test_branches(self):
        from calibration import tick
        for n in range(2,65):
            for k in range(1,n):
                self.assertLessEqual(abs(tick(k,n)*n-1000*k)*2,n)
