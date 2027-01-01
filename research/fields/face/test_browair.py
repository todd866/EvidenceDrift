import unittest
import numpy as np
from browair import pockets,operator,patches,solve


class Air(unittest.TestCase):
    def test_require_two_walls_and_length(self):
        slab = np.array([[0,2100,0,0,0,2100],[2100,0,0,0,0,0],
                         [2100,0,0,600,0,2100],[0,0,0,2100,0,2100]])[:,:,None]
        np.testing.assert_array_equal(pockets(slab,slab>1500,500,3).ravel(),
                                      [True,False,False,False])

    def test_direct_patch(self):
        mask = np.ones((77,1,8),dtype=bool)
        op = operator(mask,1)
        d,a,r = patches([op],np.ones((77,8),dtype=bool),4)
        np.testing.assert_allclose(a,1)
        np.testing.assert_allclose(d,0)
        _,C = solve(mask,1,[10,34,67,43],4)
        np.testing.assert_allclose(r[0,[0,24,25,49]],np.diag(C),rtol=1e-10)

    def test_corner_weights(self):
        flag = np.zeros((77,8),bool)
        flag[5,1] = True
        _,a,_ = patches([(np.zeros(70),np.eye(70))],flag,4)
        self.assertAlmostEqual(a[0],1/(9*5*4))
        self.assertEqual(np.count_nonzero(a),1)
