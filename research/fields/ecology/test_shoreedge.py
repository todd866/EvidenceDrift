from unittest import TestCase
import numpy as np
from shoreedge import distance, segments, east_land


class Shore(TestCase):
    def test_slope(self):
        z = np.tile(np.array([-3.,1.,5.]),(4,1))
        for flip in (False,True):
            lines = segments(z,0,np.array([2.,4.]),flip)
            np.testing.assert_allclose(lines[:,:,1],3)
            np.testing.assert_allclose(distance(np.array([[1.,4.],[5.,7.]]),lines),[1,4])

    def test_zero_endpoint(self):
        lines = np.array([[[0.,0.],[0.,0.]],[[0.,1.],[0.,2.]]])
        np.testing.assert_allclose(distance(np.array([[3.,6.],[1.,0.]]),lines),[5,1])

    def test_headland(self):
        line = np.array([[[0.,1.],[4.,1.]],[[4.,1.],[1.,3.]],[[1.,3.],[4.,5.]]])
        p = np.array([[2.,0.],[2.,2.],[2.,3.],[2.,4.],[1.,4.]])
        np.testing.assert_array_equal(east_land(p,line),[0,1,0,1,1])

    def test_disconnected(self):
        z = np.array([[-1.,1.,1.,-1.]]*3)
        self.assertTrue(np.all(segments(z,0,np.ones(2))[:,:,1]==.5))
