import os
import unittest
from pathlib import Path
import numpy as np
from niletime import workbook,figure,envelope,ancient,substitutions


class Continuity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root=Path(os.environ['NILE_DIR'])
        cls.n,cls.groups,cls.early,cls.later=workbook(cls.root)

    def test_partition(self):
        self.assertEqual((self.n,len(self.groups)),(100,78))
        self.assertEqual(sum(map(len,self.groups)),241)
        for group in self.groups:
            for _,v in group:
                self.assertEqual(sum(v[:2]>0),1)
        self.assertEqual(len(substitutions(self.groups,0,1)),30)
        np.testing.assert_array_equal(envelope(self.groups,[0])[0],[37,50,68])

    def test_geometry(self):
        bars=figure(self.root)
        self.assertEqual(len(bars),75)
        top=np.stack([g[0][1] for g in self.groups])
        hit=np.abs(bars[:,None,:]-top[None,:,:]).max(axis=2)<=.0001
        self.assertEqual(hit.any(axis=1).sum(),74)
        self.assertEqual(hit.any(axis=0).sum(),74)
        self.assertTrue(np.all(bars[:,6:]<.27))

    def test_covariance(self):
        a,b,se,_=ancient(self.early,self.later)
        self.assertAlmostEqual(a.sum(),1)
        self.assertAlmostEqual(b.sum(),1)
        cov=np.diag(se**2)
        for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
            cov[i,j]=cov[j,i]=(se[k]**2-se[i]**2-se[j]**2)/2
        np.testing.assert_allclose(cov.sum(axis=0),0,atol=1e-12)
        self.assertGreaterEqual(np.linalg.eigvalsh(cov).min(),-1e-12)
