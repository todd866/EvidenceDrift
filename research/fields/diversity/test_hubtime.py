import unittest
from hubtime import np, partition, within, shuffle, heldout, generate


class Tests(unittest.TestCase):
    def test_bins(self):
        np.testing.assert_equal(partition(np.array([0,5000,5001,10000,10001,20001])),[0,1,2,2,3,4])

    def test_covariance(self):
        b = np.array([0,1,0,1,1])
        y = np.array([1,2,1,4,9])
        x = np.array([1,4,5,9,1])
        a,c = within(x,b),within(y,b)
        self.assertAlmostEqual(x@y,a@c+(x-a)@(y-c))
        self.assertAlmostEqual(c[b==1].sum(),0)

    def test_shuffle(self):
        y = np.arange(6)
        b = y%2
        samples = shuffle(y,b,np.random.default_rng(42),10)
        for group in (0,1):
            t = samples[:,b==group]
            np.testing.assert_equal(np.sort(t),np.broadcast_to(y[b==group],t.shape))

    def test_fit(self):
        x = np.arange(6.)
        self.assertLess(heldout(x[:,None],2*x+1,x%3),1e-10)
        y = generate(x,2*x+1,x%3,np.zeros((2,6)),True,1.)
        np.testing.assert_allclose(y[0],2*x+1)
