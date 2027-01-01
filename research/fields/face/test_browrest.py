from unittest import TestCase
from itertools import product
import numpy as np
from browrest import CASES, supports, run, build
from browcompare import read as earlier
from restsummary import read, pairs


class Springs(TestCase):
    def test_support(self):
        mask = np.ones((8,3,8),dtype=bool)
        model = build(mask,0)
        nodes = model[0]
        for edge,k in CASES:
            springs = supports(nodes,edge,k)
            self.assertAlmostEqual(springs.sum(),k)
            if k:
                self.assertEqual(np.count_nonzero(springs),128 if edge=='frame' else 72)
        a = run(mask,model,4,'flat',.1,duration=20)
        b = run(mask,model,4,'flat',.1,duration=20,anchors=np.zeros(len(nodes)))
        np.testing.assert_allclose(a,b,rtol=1e-12)
        for bad in (-np.ones(len(nodes)),np.zeros(1),np.full(len(nodes),np.nan)):
            with self.assertRaises(ValueError):
                run(mask,model,4,'flat',.1,anchors=bad)

    def test_mirror(self):
        mask = np.ones((8,3,8),dtype=bool)
        model = build(mask,0)
        results = [run(mask,model,4,'flat',.1,normal=(s*.6,.8,0),
                       anchors=supports(model[0],'frame',80),duration=100) for s in (-1,1)]
        np.testing.assert_allclose(*results,atol=1e-10,rtol=1e-8)

    def test_results(self):
        rows = read('browrest.txt')
        old = earlier('browangle.txt','browsecond.txt')
        self.assertEqual(len(rows),80)
        for scan,(edge,k),h,a in product(('UNC','Halle'),CASES,(.1,.05),(0,3)):
            v = rows[scan,edge,k,h,a]
            self.assertTrue(np.isfinite(v).all())
            self.assertEqual(v[4],0)
            self.assertLess(v[5],.00005)
            self.assertTrue((np.diff(v[[9,10,11,12,13,14,15,7]])>=0).all())
            self.assertGreaterEqual(v[8],v[7])
            if not k:
                key = 'UNC' if scan=='UNC' else '52_512'
                self.assertEqual(v[12],old[key,a,38,0,0,h][7])
        for (x,a,*_),(y,b,*_) in zip(pairs(rows,.1),pairs(rows,.05),strict=True):
            self.assertEqual(x,y)
            self.assertLess(np.max(abs(a-b)),.25)

    def test_windows(self):
        from pathlib import Path
        import re
        rows = read('browrest.txt')
        printed = [(int(a),int(b)) for a,b in re.findall(
            r'\((\d{6}),(\d{6})\)',Path('BrowRest.lean').read_text())]
        self.assertEqual(printed,[tuple(round(rows['UNC','rims',800,h,a][i]*1e8)
                                        for a in (0,3))
                                  for h in (.1,.05) for i in (11,12,13,15)])
        for h in (.1,.05):
            cases = list(pairs(rows,h))
            self.assertEqual(sum(v[8]*v[3]<0 for _,v,_,_ in cases),3)
            self.assertEqual(sum(max(a,b)>350 for _,_,a,b in cases),9)

    def test_crossing_order(self):
        rows = read('browrest.txt')
        for h in (.1,.05):
            for i,cut,first in [(11,.002,0),(12,.00335,3),(13,.00515,0),(15,.006,3)]:
                self.assertGreater(rows['UNC','rims',800,h,first][i],cut)
                self.assertLess(rows['UNC','rims',800,h,3-first][i],cut)
