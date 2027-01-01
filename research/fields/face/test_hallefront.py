from pathlib import Path
import unittest
import numpy as np
from hallefront import adapt, block, spans_width


class Halle(unittest.TestCase):
    def test_spanning(self):
        a = np.eye(4)[None]
        self.assertFalse(spans_width(a))
        a[0,0,:] = 1
        self.assertTrue(spans_width(a))

    def test_block(self):
        a = np.zeros((16,1700,1150),np.uint8)
        a[:,8:16,16:24] = 1
        a[:8,8:16,24:32] = 1
        a[:,-1,-1] = 1
        b = block(a)
        self.assertEqual((b[1,2],b[1,3],b.sum()),(1024,512,1536))

    def test_orientation(self):
        a = np.zeros((143,212,87),np.int16)
        a[72,202,52] = 512
        a[72,201,53] = 511
        self.assertEqual(np.argwhere(adapt(a,52,512)).tolist(),[[80,24,13]])

    def test_primary(self):
        lines = Path(__file__).with_name('hallefront.txt').read_text().splitlines()
        rows = np.array([list(map(float,l.split())) for l in lines if l[0].isdigit()])
        self.assertEqual(rows.shape,(96,14))
        self.assertEqual(len(set(map(tuple,rows[:,:5]))),96)
        np.testing.assert_allclose(rows[:,6],rows[:,12]-rows[:,11],atol=.000011)
        primary = rows[(rows[:,0]==52)&(rows[:,1]==512)]
        self.assertEqual(len(primary),24)
        np.testing.assert_array_equal((primary[:,5:]<0).sum(axis=0),
                                      [24,24,20,20,16,5,4,10,9])
        self.assertEqual(sum((primary[:,11]>0)&(primary[:,12]>0)),14)
        wins = (rows[:,[5,6,12]]<0).reshape(4,24,3).sum(axis=1)
        np.testing.assert_array_equal(wins,[[24,24,10],[24,22,21],[9,19,7],[18,24,18]])
