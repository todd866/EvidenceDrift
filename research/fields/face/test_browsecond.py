from pathlib import Path
import re
from unittest import TestCase
import numpy as np
from browcompare import read, compare


class Skull(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read('browangle.txt','browsecond.txt')

    def test_grid(self):
        self.assertEqual(len(self.rows),378)
        for key,v in self.rows.items():
            self.assertTrue(np.isfinite(v).all())
            self.assertEqual(v[3],0)
            self.assertLess(v[4],.00005)
            self.assertTrue((v[5:]>0).all())
            if key[-1] == .1:
                np.testing.assert_allclose(self.rows[key[:-1]+(.05,)][5:],v[5:],rtol=.001,atol=0)

    def test_lean_inputs(self):
        pairs = [(int(a),int(b)) for a,b in re.findall(
            r'\((\d{7}),(\d{7})\)',Path('BrowSecond.lean').read_text())]
        observed = [tuple(round(1e8*self.rows['52_512',s,38,w,t,.05][7]) for s in (0,3))
                    for w in range(3) for t in (-15,0,15)]
        self.assertEqual(pairs,observed)
        self.assertTrue(all(107*(a+1)<=100*(b-1) for a,b in pairs))

    def test_contrasts(self):
        values = np.stack([v for _,v in compare(self.rows)])
        self.assertEqual(values.shape,(27,5,13))
        self.assertGreater(values[:9,1,7].min(),7)
        self.assertLess(values[1,0,7],-10)
        self.assertGreater(values[1,1,7],19)
        self.assertEqual((values[9:,1,9]<0).sum(),9)

    def test_matched(self):
        data = np.loadtxt('browmatched.txt',skiprows=2)
        self.assertEqual(data.shape,(54,9))
        for cut,a,w,t,n,full,p95,avg,peak in data:
            self.assertEqual(n,25)
            key = (f'52_{int(cut)}',a,38,w,t,.05)
            self.assertEqual(full,self.rows[key][7])
            self.assertLessEqual(max(avg,p95),peak)
        self.assertEqual(len(set(map(tuple,data[:,:4]))),54)
