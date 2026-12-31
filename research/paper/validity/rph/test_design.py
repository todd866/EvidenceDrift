import unittest
from itertools import product
from fractions import Fraction as F
from design import design,certificate,verify,additions,reduce_system,observed


class Design(unittest.TestCase):
    def test_small(self):
        for a,b,c,d in product((-1,0,1),repeat=4):
            A=[(a,b),(c,d)]
            for t in product((-1,0,1),repeat=2):
                rank,k,x=certificate(A,t)
                self.assertTrue(verify(A,t,k,x))
                self.assertEqual(rank,2 if a*d!=b*c else int(any((a,b,c,d))))
                if rank==2:
                    self.assertEqual(k,'recover')

    def test_fractional_and_invalid(self):
        self.assertEqual(certificate([[2]],[1]),(1,'recover',(F(1,2),)))
        self.assertFalse(verify([[2]],[1],'recover',[1]))
        self.assertFalse(verify([[2]],[1],'free',[1]))
        with self.assertRaises(TypeError):
            certificate([[1.5]],[1])
        with self.assertRaises(ValueError):
            certificate([[1,2],[2]],[1,0])

    def test_bridge(self):
        for expanded,local,rank,results in [
            (False,'',4,[]),(True,'',5,['visit6','refill']),
            (True,'Z',5,['Z refill']),(True,'LIS',5,['refill'])]:
            labels,cols,A,T=design(expanded,local)
            out={k:certificate(A,t) for k,t in T.items()}
            self.assertEqual({v[0] for v in out.values()},{rank})
            self.assertEqual([k for k,v in out.items() if v[1]=='recover'],results)
            if expanded:
                self.assertIn((6,1),list(additions(A,T['annual-six'])))
                self.assertIsNone(reduce_system(A,[observed()[l] for l in labels])[1])
