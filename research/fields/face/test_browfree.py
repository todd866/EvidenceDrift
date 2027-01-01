import unittest
from pathlib import Path
import numpy as np
from browfree import rigid


class Recoil(unittest.TestCase):
    def test_projector(self):
        points = np.random.default_rng(42).normal(size=(20,3))
        mass = np.arange(1,21)
        modes,P = rigid(points,mass)
        np.testing.assert_allclose(P@modes,np.eye(6),atol=1e-12)
        u = np.arange(60.)
        r = u-modes@(P@u)
        np.testing.assert_allclose(modes.T@(r*np.repeat(mass,3)),0,atol=1e-10)
        other,Q = rigid(points+np.array([2,-3,7]),mass)
        np.testing.assert_allclose(other@Q,modes@P,atol=1e-12)

    def test_report(self):
        x = np.loadtxt(Path(__file__).with_name('browfree.txt'),skiprows=1)
        self.assertEqual(x.shape,(144,19))
        a,b = x[:48],x[48:96]
        np.testing.assert_array_equal(a[:,[0,2,3,4]],b[:,[0,2,3,4]])
        np.testing.assert_array_equal(a[:,5:14]>1,b[:,5:14]>1)
        self.assertTrue(np.all(a[:,9]<1))
        self.assertEqual([sum(y[:,10]>1) for y in np.split(a,3)],[1,16,11])
        self.assertEqual(sum(a[:,11]>1),48)
        flip = (a[:,5]>1)!=(a[:,10]>1)
        self.assertEqual(sum(flip),11)
        self.assertEqual(sum(flip&(abs(a[:,5]-1)>.02)&(abs(a[:,10]-1)>.02)),2)
        self.assertEqual(sum(a[:,16]-a[:,17]>2*a[:,-1]+.000002),40)
        self.assertLess(np.max(abs(a[-16:,6:14]/x[-16:,6:14]-1)),.005)
