import unittest
from hubpower import np, accuracy, cv, standard, ndtr


class TestGradient(unittest.TestCase):
    def test_equal(self):
        self.assertEqual(accuracy(np.array([[0,1,2],[2,4,6]]),.3,np.eye(3)),.5)

    def test_orthogonal(self):
        x = np.array([[1,0,-1,0],[0,1,0,-1]])
        for t in (x,x[::-1]):
            self.assertAlmostEqual(accuracy(t,.6,np.eye(4)),ndtr(.6*np.sqrt(2)/.8))
            self.assertAlmostEqual(accuracy(t,.6,.5*np.eye(4)+.5*np.ones((4,4))),
                                   ndtr(.6*2/.8))

    def test_holdout(self):
        x = np.arange(8.)
        blocks = np.repeat(np.arange(4),2)
        np.testing.assert_allclose(cv(x[None,:],x*2+1,blocks),0,atol=1e-12)

    def test_tie(self):
        u,v,y = standard(np.array([[3,4,1,3],[2,2,1,4],[1,1,3,2]]))
        d = u-v
        z = y-d*(d@y)/(d@d)
        self.assertAlmostEqual(z@u,z@v)
