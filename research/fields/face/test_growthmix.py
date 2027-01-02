import os
import unittest
from growthmix import *


class Growth(unittest.TestCase):
    def test_schools(self):
        d,_ = read(os.environ['SOURCE'])
        self.assertEqual(d.shape,(27,5))
        self.assertEqual(sum(d[:,0]),6560)
        # Compare weighted least squares against explicit frequency expansion.
        self.assertTrue(np.allclose(schools(d,True),schools(np.repeat(d,d[:,0].astype(int),axis=0))))

    def test_substitution(self):
        x,w,c,p,ys = construct()
        base = np.column_stack([x,w])
        self.assertTrue(np.allclose(residual(p,base),residual(c,base)))
        for y in ys:
            self.assertAlmostEqual(gain(y,base,p),gain(y,base,c))

    def test_equivalence(self):
        for seed in range(5):
            x,w,c,p,(head,weight) = construct(seed,n=512)
            z = np.column_stack([x,p])
            self.assertTrue(np.allclose(z.T@head,z.T@weight))
            self.assertTrue(np.allclose(head.T@head,weight.T@weight))
            self.assertAlmostEqual(np.linalg.eigvalsh(z[:,:1].T@z[:,:1])[0],1)
            g = np.column_stack([x[:,0],w,c])
            self.assertAlmostEqual(np.linalg.eigvalsh(g.T@g)[-1]/3,.81)
            self.assertAlmostEqual(gain(head,x,p),.014)
            self.assertAlmostEqual(gain(weight,x,p),.014)
            self.assertAlmostEqual(gain(head,x,w),0)
            self.assertAlmostEqual(gain(weight,x,c),0)

    def test_direction(self):
        x,w,c,p,(head,weight) = construct()
        v = residual(p,np.column_stack([x,w]))
        self.assertLess(v@head[:,0],0)
        self.assertGreater(v@weight[:,0],0)

    def test_identical_records(self):
        for seed in range(10):
            same,a,b = identical(seed,256)
            self.assertTrue(same)
            self.assertLess(a,0)
            self.assertGreater(b,0)
