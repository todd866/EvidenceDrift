from unittest import TestCase
import os
from capewalk import Path, np, coast, distance, terrain, levels
from shelfarea import levels as old_levels


class Walk(TestCase):
    def test_slope(self):
        z = np.broadcast_to(np.arange(5, -1, -1)[:,None],(6,10))
        for lines in coast(z,1.25,np.array([2.,3.])):
            np.testing.assert_allclose(lines[:,:,0],7.5)
            np.testing.assert_allclose(distance(np.array([[0.,9.]]),lines),[7.5])

    def test_grid(self):
        root = Path(os.environ['CAPE_DATA'])
        z,s,p = terrain(root,1)
        v,t,q = terrain(root,2)
        np.testing.assert_allclose(z.reshape(120,2,120,2).mean((1,3)),v)
        np.testing.assert_allclose((p+.5)*s,(q+.5)*t)
        for age,(lo,h,hi) in levels(root):
            if 95<=age<=105:
                self.assertEqual((h,lo,hi),old_levels(root)[age])

    def test_footprints(self):
        totals = []
        for line in Path(__file__).with_name('capewalk.txt').read_text().splitlines():
            if line.startswith('arcsec'):
                size = (int(line.split()[1])//15*50)**2
            elif line[0].isdigit() and not line.startswith('2021'):
                data = line.split()
                n,maj,full,wet,k,w,l,u = map(int,data[11:])
                self.assertTrue(0<=full<=maj<=n)
                self.assertTrue(full*size<=wet<=n*size)
                self.assertGreater(100*wet,77*n*size)
                self.assertTrue(0<=w<=k*size and 0<=u<=l*size)
                self.assertLessEqual(float(data[10]),float(data[3]))
                self.assertGreaterEqual(float(data[7]),float(data[2]))
                totals.append(k==0)
        self.assertEqual((len(totals),sum(totals)),(36,17))
