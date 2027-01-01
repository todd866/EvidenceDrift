from pathlib import Path
from unittest import TestCase
import numpy as np
from browangle import direction, run, build


class Angle(TestCase):
    def test_normal(self):
        np.testing.assert_array_equal(direction(0), [0,1,0])
        np.testing.assert_allclose(direction(30), [.5,np.sqrt(.75),0])
        with self.assertRaises(ValueError):
            run(None,None,0,'flat',.1,normal=(1,1,0))

    def test_mirror(self):
        mask = np.ones((8,3,8),dtype=bool)
        system = build(mask,0)
        a,b = (run(mask,system,4,'flat',.1,normal=direction(t)) for t in (-15,15))
        np.testing.assert_allclose(a,b,rtol=1e-8,atol=1e-10)

    def test_results(self):
        def read(name,keys):
            lines = Path(__file__).with_name(name+'.txt').read_text().splitlines()[1:]
            return {tuple(row[:keys]):row[keys:] for row in
                    (np.array(line.split(),float) for line in lines)}
        pad = read('browpad',4)
        angles = read('browangle',5)
        self.assertEqual(len(angles),108)
        for (shift,site,width,angle,h),row in angles.items():
            if angle == 0:
                np.testing.assert_array_equal(row,pad[shift,site,width,h])
            self.assertEqual(row[3],0)
            self.assertLess(row[4],.00005)
            if h == .05:
                np.testing.assert_allclose(row[5:],angles[shift,site,width,angle,.1][5:],
                                           rtol=.002,atol=0)

        def change(site,width,angle,index):
            return (angles[3,site,width,angle,.05][index]
                    - angles[0,site,width,angle,.05][index])
        self.assertEqual([round(1e8*change(38,0,t,7)) for t in (-15,15)],[-95834,58397])
        for w in (0,1,2):
            for t in (-15,0,15):
                self.assertEqual(change(38,w,t,7)<0, w==0 and t<=0)
                for site in (26,51):
                    self.assertLess(change(site,w,t,1),0)
                    self.assertEqual(change(site,w,t,9)<0,(site,w,t)==(51,0,-15))
