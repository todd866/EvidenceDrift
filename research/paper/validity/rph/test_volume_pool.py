from unittest import TestCase
from itertools import permutations
from volume_pool import pool, drop, RAW, ADJ, odds


class VolumePool(TestCase):
    def test_figure(self):
        self.assertEqual(list(map(sum,zip(*RAW.values()))),[17260,129941,11380,92477])
        for r,expected in [(odds(list(RAW.values())),(1,.92,1.10,55.73,.93)),
                           (pool(ADJ),(.85,.76,.94,7.12,.003))]:
            self.assertEqual(tuple(round(x,2) for x in r[:4]),expected[:4])
            self.assertEqual(round(r[-1],3 if r[-1]<.01 else 2),expected[-1])

    def test_paper_not_row(self):
        self.assertEqual(drop('18'),['15','17','24'])
        self.assertEqual(len(drop('17')),4)
        with self.assertRaises(ValueError):
            pool(['15','15'])
        for keys in permutations(drop('17')):
            self.assertAlmostEqual(pool(keys)[0],.861617836,8)

    def test_uncertainty(self):
        for keys in (drop(),drop('17')):
            a,b=pool(keys),pool(keys,True)
            self.assertEqual(a[0],b[0])
            self.assertLess(a[2],1)
            self.assertGreater(b[2],a[2])
            self.assertEqual(b[2]>1,"17" not in keys)

    def test_matrix_replay(self):
        # Independent weighted projection and tabulated 97.5% t critical values.
        import numpy as np
        for keys,critical in [(drop(),2.776445105),(drop('17'),3.182446305)]:
            y,se=np.array([ADJ[k] for k in keys]).T
            one=np.ones(len(keys))
            w=np.diag(se**-2)
            resid=w-np.outer(w@one,w@one)/(one@w@one)
            df=len(keys)-1
            tau=max(0,(y@resid@y-df)/np.trace(resid))
            v=np.linalg.inv(np.diag(se**2+tau))
            mu=(one@v@y)/(one@v@one)
            scale=max(1,(y-mu)@v@(y-mu)/df)
            delta=critical*np.sqrt(scale/(one@v@one))
            np.testing.assert_allclose(pool(keys,True)[:3],np.exp([mu,mu-delta,mu+delta]),rtol=1e-8)
