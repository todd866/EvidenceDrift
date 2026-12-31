import unittest
from pathlib import Path
import numpy as np
from advance import gains

HERE = Path(__file__).parent


class Advance(unittest.TestCase):
    def test_equal_translation(self):
        for gap in ([-2.,0.,3.],[-7.,-4.],[1.,2.]):
            g = np.array(gap)
            y = gains(g,np.ones_like(g),2.,[0,1,4])
            np.testing.assert_allclose(y[1],0,atol=1e-8)

    def test_one_spring(self):
        # Same weights, both active. 100*t^2+100*(t+1)^2=1600
        y = gains(np.array([0.]),np.array([1.]),100.,[0,1,4])
        self.assertAlmostEqual(y[0,1],np.sqrt(8)-(np.sqrt(31)-1)/2)

    def test_replay(self):
        before = {}
        for line in (HERE/'transfer.txt').read_text().splitlines():
            r = line.split()
            if len(r)==12 and r[1]=='25' and r[2] in ('0','native'):
                before[r[0]+('native' if r[2]=='native' else ''),r[3],r[4]] = float(r[6])
        rows,controls = {},{}
        for line in (HERE/'advance.txt').read_text().splitlines():
            r = line.split()
            if r[0]=='control' and r[1]!='=':
                controls[tuple(r[1:3])] = float(r[3])+float(r[4])
            if len(r)==13 and r[3] in ('all','high','rest'):
                rows[tuple(r[:4])] = np.array(r[4:11],float)
        self.assertEqual((len(rows),len(before),len(controls)),(50,30,10))
        for key,v in before.items():
            self.assertAlmostEqual(rows[key+('all',)][0],v,places=4)
        for key,v in controls.items():
            all_,hi,other = [rows[key+('4',band)] for band in ('all','high','rest')]
            np.testing.assert_allclose(all_,hi+other,atol=.00011)
            self.assertAlmostEqual(v,all_[3],delta=.00011)
