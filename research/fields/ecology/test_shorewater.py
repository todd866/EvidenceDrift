from unittest import TestCase
import numpy as np
from shorewater import atlantic,coverage,index,START


class Water(TestCase):
    def test_ocean(self):
        a = np.array([[80,80,40,80],[40,40,80,40],[80,40,80,40]])
        np.testing.assert_array_equal(atlantic(a),[[1,1,0,0],[0,0,0,0],[1,0,0,0]])

    def test_alignment(self):
        for f in (1,2):
            mask = np.zeros((240//f,240//f),bool)
            mask[124//f,128//f] = True
            r,c = index(mask,f)
            # Directly convert the north-west corner into WorldCover pixels.
            lat,lon = 34.5-124/240,-7.5+128/240
            np.testing.assert_allclose(np.array([r[0],c[0]])*50*f+START,
                                       [(36-lat)*12000,(lon+9)*12000])

    def test_blocks(self):
        a = np.arange(120).reshape(10,12)%3==0
        block = coverage(a,2)
        for i,j in np.ndindex(block.shape):
            self.assertEqual(block[i,j],a[2*i:2*i+2,2*j:2*j+2].sum())

    def test_outside(self):
        with self.assertRaises(AssertionError):
            index(np.ones((1,1),bool),1)
