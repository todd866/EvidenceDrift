from pathlib import Path
from unittest import TestCase
import os
import re
import numpy as np
from browwide import (load,templates,action,shape,operators,CORNERS,SPACING,
                      geometry,prepare,simulate)
from browproject import build, operator
from widecompare import read, compare


class Solver(TestCase):
    @classmethod
    def setUpClass(cls):
        load(os.environ['WIDE_LIB'])

    def test_scatter(self):
        # Compare compiled gathers with the older independent sparse assembly.
        mask = np.ones((12,5,8),bool)
        mask[3:7,1:3,2:4] = False
        nodes,points,_,K,elements,_,_ = build(mask,3)
        delta = -3*np.exp(-.5*((nodes[:,0]-38)/8)**2)
        model = templates(elements,delta,len(nodes))
        u = np.random.default_rng(42).standard_normal(points.shape)
        v = 2*u
        action(model,u,v,np.ones(len(nodes)))
        np.testing.assert_allclose(-v.ravel(),K@u.ravel(),atol=1e-12)

    def test_shear(self):
        for centre in [(75,21,30),(74,21,43),(91,19,40)]:
            nodes = CORNERS+centre
            delta = shape(nodes,3,8)
            points = nodes*SPACING
            points[:,1] += delta
            A = np.array([[.2,.1,.4],[-.2,.4,.7],[.1,.2,-.3]])
            for at in (2*CORNERS-1)/np.sqrt(3):
                B = operators(at,delta[None,:])[0]
                u = (points@A.T+3).ravel()
                np.testing.assert_allclose(B@u,[.2,.4,-.3,-.1,.9,.5],atol=1e-12)
                if centre[-1]==30:
                    np.testing.assert_allclose(B,operator(at,delta[4]-delta[0]),atol=1e-12)
        with self.assertRaises(AssertionError):
            operators(np.zeros(3),np.arange(8)[None,:])

    def test_matching(self):
        counts = np.load(os.environ['WIDE_COUNTS'])
        reference = geometry(counts,'strip')
        full = geometry(counts,'full')
        self.assertEqual(full.sum(),191554)
        for mask in (reference,full):
            a = mask[:,:56,:]
            self.assertTrue(np.all(a[68:76,:,32:36].any(axis=1)))
            for x in range(68,77):
                for z in range(32,37):
                    def depth(b):
                        return np.where(b[x-1:x+1,:,z-1:z+1].any(axis=(0,2)))[0].min()
                    self.assertEqual(depth(a),depth(reference))

    def test_legacy(self):
        counts = np.load(os.environ['WIDE_COUNTS'])
        mask = geometry(counts,'strip')
        # Restore the former non-tapered width for an exact comparison.
        from unittest.mock import patch
        def former(nodes,amount,taper):
            return -amount*np.exp(-.5*((nodes[:,0]-72)/8)**2)
        with patch('browwide.shape',former):
            values = simulate(prepare(mask,3,8),.1)
        old = np.loadtxt('browsecond.txt',skiprows=2)
        row, = old[(old[:,:8]==[52,512,3571,3,38,0,0,.1]).all(axis=1)]
        np.testing.assert_allclose([*values[:6],values[-1]],row[[9,10,11,12,13,19,15]],atol=6e-9,rtol=0)

    def test_extensions(self):
        counts = np.load(os.environ['WIDE_COUNTS'])
        strip,above,below,both = [geometry(counts,k) for k in ('strip','above','below','both')]
        np.testing.assert_array_equal(above|below,both)
        np.testing.assert_array_equal(above&below,strip)

    def test_report(self):
        rows = read('browwide.txt')
        self.assertEqual(len(rows),34)
        for key,v in rows.items():
            self.assertTrue(np.all(np.isfinite(v)))
            self.assertEqual(v[4],0)
            self.assertLess(v[5],.00004)
            self.assertTrue((np.diff(v[8:])>=0).all())
            self.assertGreaterEqual(v[7],v[-1])
        changes = dict(compare(rows))
        self.assertEqual(len(changes),19)
        for key,v in changes.items():
            name,t,h = key
            if h!=.1:
                self.assertLess(max(abs(v-changes[name,t,.1])),.4)
            self.assertLess(v[4],0)
            self.assertGreater(v[0],0)
            self.assertEqual(v[-1]<0,name in ('both','frame','full'))
            if name=='full':
                self.assertLess(v[-1],-6)
        printed = [(int(a),int(b)) for a,b in re.findall(
            r'\((\d{6,7}),(\d{6,7})\)',Path('BrowWide.lean').read_text())]
        self.assertEqual(printed,[tuple(round(rows[name,a,8,.1][-1]*1e8) for a in (0,3))
                                  for name in ('strip','above','below','both')])

    def test_longer(self):
        rows = read('browwide.txt')
        late = {}
        for line in Path('widelate.txt').read_text().splitlines()[1:]:
            domain,a,h,*values = line.split()
            v = np.array(values,float)
            self.assertEqual(v[2],0)
            self.assertLess(v[3],.00004)
            np.testing.assert_array_equal(v[6:10], rows[domain,int(a),8,float(h)][8:])
            late[domain,int(a)] = v[-1]
        for domain in ('strip','both','full'):
            self.assertEqual(late[domain,3]<late[domain,0],domain!='strip')
