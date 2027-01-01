from pathlib import Path
import unittest
import numpy as np
from browrear import CORNERS, SPACING, measures, rays


class Rear(unittest.TestCase):
    def test_strain(self):
        points = CORNERS*SPACING
        # Compression only, simple shear, uniaxial tension and rigid rotation.
        grads = [-np.eye(3), np.array([[0,2,0],[0,0,0],[0,0,0]]),
                 np.diag([0,0,3]),np.array([[0,1,0],[-1,0,0],[0,0,0]])]
        d = np.array([(points@a.T).ravel() for a in grads])[:,None,:]
        np.testing.assert_allclose(measures(d),np.repeat([[0],[1],[3],[0]],3,axis=1),atol=1e-12)

    def test_geometry(self):
        cells = np.array([[14,0,2],[14,1,2],[14,3,2],[15,1,3],[15,2,3],
                          [34,2,3],[34,0,3]])
        a,b,c = rays(cells,[[cells[2]]])
        self.assertEqual((list(a),list(b),list(c)),([0,6],[2,5],[5]))

    def test_prior(self):
        here = Path(__file__).parent
        prior = [float(l.split()[-3]) for l in (here/'browpads.txt').read_text().splitlines()
                 if l.startswith('matched')]
        rows = np.loadtxt(here/'browrear.txt',skiprows=1,comments='front')
        self.assertEqual(rows.shape,(48,13))
        np.testing.assert_allclose(rows[:,4],prior,atol=.00001)
        np.testing.assert_allclose(rows[:,6],rows[:,7])
        np.testing.assert_allclose(rows[:,6],rows[:,12]-rows[:,11],atol=.000011)

    def test_summary(self):
        rows = np.loadtxt(Path(__file__).with_name('browrear.txt'),skiprows=1,comments='front')
        counts = (rows[:,[4,5,6,10]]<0).reshape(4,12,4).sum(axis=1)
        np.testing.assert_array_equal(counts,[[11,12,12,0],[9,12,0,5],[12]*4,[12]*4])
        self.assertTrue((rows[24:,12]<0).all())
        self.assertTrue((rows[:,6]*rows[:,8]>0).all())
        self.assertEqual(sum(rows[24:,6]*rows[24:,9]<0),2)
