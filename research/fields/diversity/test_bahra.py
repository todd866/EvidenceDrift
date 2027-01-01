import unittest
from bahra import np, clr, distances


class Tests(unittest.TestCase):
    def test_scale_invariance(self):
        x = np.array([[1.,2.,3.],[4.,5.,6.]])
        np.testing.assert_allclose(clr(x),clr(x*np.array([[3.],[.01]])),atol=1e-12)

    def test_centroids(self):
        x = np.array([[1,2],[3,4],[5,6],[7,8]])
        d = distances(x,np.array([0,0,1,1]),np.array([[2,3]]),'clr')
        np.testing.assert_allclose(d,[[0,np.sqrt(32)]])

    def test_column_units(self):
        x = np.array([[1,2],[3,4],[5,6],[7,8]])
        y = np.array([0,0,1,1])
        np.testing.assert_allclose(distances(x,y,x,'standard'),
                                   distances(x*[100,.2],y,x*[100,.2],'standard'))
