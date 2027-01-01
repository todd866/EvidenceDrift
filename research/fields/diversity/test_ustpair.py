import unittest
from ustpair import np,overlap,fraction,break_up,fitgrid,expected,D,rate

class Paired(unittest.TestCase):
    def test_overlap(self):
        d=np.array([0,.001,.02,.1])
        x=np.array([.001,.002,.02,.15])
        np.testing.assert_allclose(overlap(x,d),np.maximum(0,x[:,None]-d).sum(axis=0))
    def test_single(self):
        for r in (22,92,206):
            self.assertAlmostEqual(expected(.4,r,r),r,places=4)
            self.assertAlmostEqual(rate(.4,r,r),r)
            self.assertAlmostEqual(fraction(.4,r,r,.002),.4)
    def test_grid(self):
        for step in (1,10):
            d=D[::step]
            mix=.31023*np.exp(-21.8*d)+.68977*np.exp(-206*d)
            rates,better=fitgrid(np.array([mix,np.exp(-92*d)+.19]),d)
            self.assertEqual(list(rates),[92,92])
            self.assertEqual(list(better),[True,False])
    def test_breaks(self):
        rng=np.random.default_rng(42)
        x=rng.exponential(.01,5000)
        obs=break_up(rng,x,40)
        self.assertAlmostEqual(obs.sum(),x.sum(),places=9)
        self.assertTrue(np.all(obs>0))
        self.assertTrue(133<1/obs.mean()<147)
