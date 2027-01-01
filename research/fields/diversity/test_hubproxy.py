import unittest
from hubproxy import np, solve, proxy


class TestProxy(unittest.TestCase):
    def test_choice(self):
        np.testing.assert_equal(proxy(np.array([-4,-2,0,2,4]),3),[1,.5,.5,.5,0])

    def test_recover(self):
        g = np.array([.3,.3])
        east = np.array([[.4,.7]])
        obs = .1*g + .2*east + .7*np.array([.55,.5])
        w,k = solve(obs,np.array([.1]),g,.5,east)
        np.testing.assert_allclose([w[0],k[0]],[.7,.55])

    def test_clip(self):
        w,k = solve(np.array([[.55,.4],[.6,.9]]),np.zeros(2),np.zeros(2),.5,
                    np.array([[.4,.7],[.4,.7]]))
        np.testing.assert_equal(w,[1,0])
        self.assertAlmostEqual(k[0],.55)
        self.assertTrue(np.isnan(k[1]))
