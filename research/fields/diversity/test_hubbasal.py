import unittest
from hubbasal import np, shares, move


class TestBasal(unittest.TestCase):
    def test_scaling(self):
        x = np.array([.43,.44,.49])
        np.testing.assert_allclose(shares(x,.48,move(.36,.48,2)),2*shares(x,.48,.36))

    def test_clipping(self):
        np.testing.assert_allclose(shares(np.array([.4,.51]),.5,.3),[.5,0])

    def test_boundary(self):
        n,g = .46232658,.47115795
        d = (g-n)/.1
        u = g+.42*d
        np.testing.assert_allclose(shares(np.array([n,g]),u,u-d),[.52,.42])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            shares(np.array([.47]),.48,.48)
