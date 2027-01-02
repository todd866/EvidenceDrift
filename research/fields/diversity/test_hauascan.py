import unittest
import numpy as np
from hauascan import profile,distance,shuffle_check


class Scans(unittest.TestCase):
    def test_tied_ranks(self):
        x=np.repeat([1.,4.,8.,12.],10)
        a=profile(x,10)
        np.testing.assert_allclose(a[-2:],[.125,.875])
        np.testing.assert_allclose(a,profile(x**2,10))
        self.assertEqual(distance(a,profile(x[::-1],10))[1],0)

    def test_end_orders(self):
        rng=np.random.default_rng(16)
        for _ in range(500):
            a,b=rng.uniform(size=(2,22))
            gap=abs(np.sort(a[-2:])-np.sort(b[-2:]))
            v=distance(a,b)
            self.assertAlmostEqual(v[4],gap.mean())
            self.assertEqual(v[5],float(gap.max()>=.25))

    def test_shuffle(self):
        x=np.arange(100)
        y=np.tile([0,1],50)
        n,observed,avg,smaller=shuffle_check({'x/a':[x,x],'x/b':[y,y],'z/c':[x,x]},5000)
        self.assertEqual(n,2)
        np.testing.assert_allclose(observed,0)
        self.assertTrue(np.all(avg>0))
        self.assertTrue(np.all(abs(smaller-2500)<150))
