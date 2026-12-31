import os
import unittest
from teouma import np,load,design,loo,TABLE,GROUP,errors


class Reference(unittest.TestCase):
    def setUp(self):
        self.site,self.sex,self.x,self.y = load(os.environ["HOWELL"])

    def test_refits(self):
        g = np.array(GROUP)[self.site]
        z = design(self.sex,self.x)[:,3:]
        rng = np.random.default_rng(907)
        draw = np.concatenate([rng.choice(np.flatnonzero((g==j)&(self.sex==s)),27,replace=False)
                               for j in range(5) for s in (0,1)])
        a,b = z[draw],g[draw]
        result = loo(a,b)
        for i in range(len(draw)):
            use = np.arange(len(draw))!=i
            means = np.array([a[use&(b==k)].mean(axis=0) for k in range(5)])
            r = a[use]-means[b[use]]
            d = means-a[i]
            scores = (d*np.linalg.solve(r.T@r,d.T).T).sum(axis=1)
            self.assertEqual(result[i],scores.argmin())

    def test_log_shape(self):
        x = self.x
        np.testing.assert_allclose(design(self.sex,x)[:,3:],design(self.sex,x+2)[:,3:],atol=1e-12)
        self.assertEqual(TABLE.sum(),270)
        self.assertEqual(TABLE.trace(),196)
        self.assertEqual(TABLE[:2,:2].sum()+TABLE[2:,2:].sum(),251)

    def test_held_out(self):
        d = design(self.sex,self.x)
        fold = self.site==0
        e = list(errors(self.site,d,self.y))
        z = self.y.copy()
        z[fold]+=5
        for a,b in zip(e,errors(self.site,d,z)):
            np.testing.assert_allclose(b[fold]-a[fold],5)
