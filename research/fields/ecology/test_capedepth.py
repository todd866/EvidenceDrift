from unittest import TestCase
import os
import pymupdf
from capedepth import Path, TARGETS, shifts, terrain, product, accepted, runs, np


class Depth(TestCase):
    def test_source(self):
        with pymupdf.open(Path(os.environ['CAPE_DATA'])/'dor.pdf') as doc:
            s = ' '.join(doc[23].get_text().split())
        for age,d in TARGETS:
            self.assertIn(f'{d} km (at {age} ka)',s)
        self.assertIn('231 km west',s)

    def test_geometry(self):
        root = Path(os.environ['CAPE_DATA'])
        results = list(shifts(*terrain(root,1)))
        self.assertEqual(len(results),64)
        for bits,(lo,hi,side,corner,anywet) in zip(product((True,False),repeat=6),results):
            a,b,c,d,e,f = bits
            self.assertEqual(side<=3.45,f and e and (c or (d and b)))
            self.assertEqual(anywet<=3.45,a or b or c)
            self.assertLessEqual(anywet,corner)
            self.assertLessEqual(corner,side)
            self.assertEqual(hi<=3.45,side<=3.45)
            self.assertEqual(lo<=3.45,side<=3.45)
        self.assertEqual(sum(row[3]<=3.45 for row in results),18)

    def test_windows(self):
        d = np.array([[[1,1.1]],[[.95,1.05]],[[1,1.2]],[[1,1]]])
        self.assertEqual(runs(accepted(d,1,.1)),'0.5-1.0,2.0-2.0')
