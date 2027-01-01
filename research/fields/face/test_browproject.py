from unittest import TestCase
from pathlib import Path
import numpy as np
from browproject import CORNERS,SPACING,operator,brick,material
from voxel import brick as original


class Shape(TestCase):
    def test_baseline(self):
        np.testing.assert_allclose(brick(0),original(SPACING),atol=1e-14)

    def test_skew(self):
        gradient = np.array([[.2,.1,.4],[-.2,.4,.7],[.1,.2,-.3]])
        expected = np.array([.2,.4,-.3,-.1,.9,.5])
        for slope in [-.23,0,.23]:
            points = CORNERS*SPACING
            points[:,1] += slope*points[:,0]
            volume = np.linalg.det(points[[4,2,1]]-points[0])
            self.assertAlmostEqual(volume,2)
            u = (points@gradient.T+3).ravel()
            for at in (2*CORNERS-1)/np.sqrt(3):
                np.testing.assert_allclose(operator(at,slope)@u,expected,atol=1e-12)
            self.assertAlmostEqual(u@brick(slope)@u,volume*expected@material()@expected)

    def test_comparisons(self):
        rows = Path(__file__).with_name('browproject.txt').read_text().splitlines()[1:]
        values = {(int(a),int(b),c,float(h)):np.array(list(map(float,v)))
                  for a,b,c,h,*v in (line.split() for line in rows)}
        self.assertEqual(len(values),24)
        for (a,b,c,h),v in values.items():
            self.assertEqual(v[3],0)
            self.assertLess(v[4],.000022)
            if h==.05:
                np.testing.assert_allclose(v[5:],values[a,b,c,.1][5:],rtol=.0015,atol=0)
            if c=='fitted':
                self.assertEqual(v[0],45)
        for c in ('flat','fitted'):
            p = [values[a,38,c,.1][7] for a in (-3,0,3)]
            self.assertTrue(p[0]>p[1]>p[2])
        for site in (26,51):
            self.assertEqual([values[a,site,'flat',.1][0] for a in (0,3)],[10,6])
