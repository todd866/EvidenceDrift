import unittest
from statistics import correlation
import numpy as np
from oahub import arc,corr,travel,read,capacity_report
from pathlib import Path
import os


class Hub(unittest.TestCase):
    def test_sphere(self):
        p = np.array([[0,179],[0,-179],[90,0]])
        d = arc(p,p)
        np.testing.assert_allclose(d,d.T)
        self.assertAlmostEqual(d[0,1],6371*np.pi/90)
        self.assertAlmostEqual(d[0,2],6371*np.pi/2)

    def test_scores(self):
        x = np.array([[1.,2.,3.,5.],[4.,5.,8.,1.]])
        y = np.array([3.,1.,5.,7.])
        np.testing.assert_allclose(corr(x,y),[correlation(row,y) for row in x])
        ages = np.array([0,0,8500,9300])
        np.testing.assert_allclose(corr(x,y,ages),corr(x+[7,7,-4,-4],y+[8,8,2,2],ages))

    def test_data_and_land(self):
        data,cap,g = read(Path(os.environ['HUB_DIR']))
        self.assertEqual(len(cap),147)
        self.assertEqual((data[:,4]>.75).sum(),81)
        self.assertTrue((data[:,0]<45000).all())
        anchors = np.array([[33.25,48.25],[33.75,48.25]])
        c,paths,d = travel(anchors,g,-80,0)
        self.assertTrue(np.isfinite(paths).all())
        for i in [0,1]:
            j = d[:,i].argmin()
            self.assertAlmostEqual(paths[j,i],0)
            self.assertAlmostEqual(paths[j,1-i],6371*np.pi/360)

    def test_regional_comparison(self):
        _,cap,_ = read(Path(os.environ['HUB_DIR']))
        for t in range(46,71,2):
            by = {region:m for region,y,m,_,_ in cap if y==t}
            self.assertGreater(by['North India'],by['Persian Plateau'])
            self.assertGreater(by['Persian Plateau'],by['Levant'])
