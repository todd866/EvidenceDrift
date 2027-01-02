import unittest
import numpy as np
from hauamap import neighbours, match, evaluate


class Maps(unittest.TestCase):
    def test_distance(self):
        rng=np.random.default_rng(16)
        wide=rng.normal(size=(500,6))
        line=wide[:20].copy()
        for dims in [2,3]:
            d,i=neighbours(line,wide,dims)
            brute=np.linalg.norm(line[:,None,:dims]-wide[None,:,:dims],axis=2)
            brute[brute<1e-6]=np.inf
            np.testing.assert_array_equal(i,np.argsort(brute,axis=1)[:,:3])
            np.testing.assert_allclose(d,np.sort(brute,axis=1)[:,:3])

    def test_blind_selection(self):
        x=np.arange(200.)
        a=np.zeros((200,6))
        a[:,0]=x
        a[:,5]=x
        far=a.copy()
        far[:,1]=10
        near=a.copy()
        near[:,1]=.02
        near[:,5]=-x
        out=match({'s':[('line',a)]},{'s':[('far',far),('near',near)]})
        self.assertEqual(out[0][2],'near')

    def test_no_sliding(self):
        x=np.arange(100.)
        a=np.zeros((100,6))
        a[:,5]=x
        d=np.zeros(100)
        d[:3]=1
        d[-2:]=1
        row=evaluate([('s','line','map',a,d,x)],.1)[0]
        self.assertTrue(np.isnan(row[5]).all())
        np.testing.assert_allclose(row[6],[91/95,91/95])
        self.assertAlmostEqual(row[3],1.)
