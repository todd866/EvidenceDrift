from pathlib import Path
import os
from unittest import TestCase
import numpy as np
from browfield import gradients, sampler
from browwide import operators, material, principal, CORNERS, SPACING
from fieldcompare import zones, data, crossing
from widecompare import read


class Sensor(TestCase):
    def test_reference(self):
        sample = sampler(os.environ['WIDE_LIB'])
        rng = np.random.default_rng(42)
        n = 400
        idx = np.arange(n*8,dtype=np.int32).reshape(n,8)
        delta = np.repeat(rng.uniform(-1,1,(n,2,1,2)),2,axis=2).reshape(n,8)
        slopes = gradients(delta.ravel(),idx)
        B = operators(np.zeros(3),delta)
        ref = np.zeros((n,3))
        obs = ref.copy()
        for w in [.05,.1,.1,.05]:
            u = rng.normal(size=(8*n,3))
            sample(n,idx,slopes,u,obs,w)
            e = np.einsum('ijk,ik->ij',B,u.reshape(n,24))
            ref[:,:2] = np.maximum(ref[:,:2],principal(e))
            ref[:,2] += .5*w*np.sum((e@material())*e,axis=1)
            np.testing.assert_allclose(obs,ref,rtol=1e-11,atol=1e-12)

    def test_uniform(self):
        sample = sampler(os.environ['WIDE_LIB'])
        idx = np.arange(8,dtype=np.int32)[None,:]
        for c in (-1.,0.,1.):
            out = np.zeros((1,3))
            sample(1,idx,np.zeros((1,2)),c*CORNERS*SPACING,out,1.)
            np.testing.assert_allclose(out,[[max(0,c),max(0,-c),3.75*c*c]],atol=1e-12)

    def test_cut(self):
        self.assertEqual(crossing(np.array([2,1,3,1]),np.array([1,3,2,1]),1),(1,1,1))


class Results(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ['FIELD_ROOT'])
        cls.cells = np.load(cls.root/'cells.npy')
        cls.parts = zones(cls.cells)
        cls.cases = [(.1,8),(.2,8),(.1,4),(.1,12)]

    def test_existing_readings(self):
        rows = read('browwide.txt')
        for h,taper in self.cases:
            for a,w,v in zip([0,3],[8,taper],data(self.root,h,taper)):
                self.assertEqual(v.shape,(191554,3))
                self.assertTrue(np.all(np.isfinite(v)) and np.all(v>=0))
                row = rows['full',a,w,h]
                rear = v[self.parts['rear'],0]
                observed = [np.quantile(v[self.parts['front'],0],.95),
                            np.max(rear), np.quantile(rear,.95)]
                np.testing.assert_allclose(observed,row[[6,7,11]],rtol=0,atol=6e-9)

    def test_all_rear_prefixes(self):
        from fieldrear import ranks
        for h,taper in self.cases:
            a,b = [v[self.parts['rear'],:2] for v in data(self.root,h,taper)]
            self.assertEqual(len(a),32)
            self.assertEqual((a[:,0]>b[:,0]).sum(),28)
            self.assertGreaterEqual(((a[:,0]>b[:,0])&(a[:,1]<b[:,1])).sum(),19)
            for x,y in [(b[:,0],a[:,0]),(a[:,1],b[:,1])]:
                self.assertTrue(np.all(np.cumsum(ranks(y)-ranks(x)-2)>0))
                for c in np.unique(np.r_[x,y]):
                    self.assertLessEqual(np.maximum(x-c,0).sum(),np.maximum(y-c,0).sum())
            t,c = (b-a).sum(0)
            self.assertTrue(.81 < -t/c < .875)

    def test_distant(self):
        from fieldcontact import rings
        d = rings(self.cells)
        self.assertEqual((d==0).sum(),52)
        self.assertEqual((d>=4).sum(),191015)
        self.assertTrue(np.all(d[self.parts['rear']]==4))
        for h,taper in self.cases:
            a,b = data(self.root,h,taper)
            for k in range(5):
                x,y = [np.sort(v[d>=k,:2],axis=0) for v in (a,b)]
                self.assertTrue(np.all(y.sum(0)>x.sum(0)))
                self.assertLess(y[-1000:,0].sum(),x[-1000:,0].sum())
                self.assertGreater(y[-1000:,1].sum(),x[-1000:,1].sum())
            self.assertLess((b[:,0]>.01).sum(),(a[:,0]>.01).sum())
            self.assertGreater((b[:,1]>.01).sum(),(a[:,1]>.01).sum())

    def test_summary(self):
        old = read('browwide.txt')
        lines = Path('browfield.txt').read_text().splitlines()[1:]
        self.assertEqual(len(lines),6)
        for line in lines:
            a,w,h,*current = line.split()
            np.testing.assert_array_equal(np.array(current,float),old['full',int(a),int(w),float(h)][2:])

    def test_intervals(self):
        from fieldrange import bounds
        cases = 0
        for h,taper,k,diff in bounds(self.root):
            cases += 1
            self.assertTrue((diff[45:2661,0]<0).all())
            self.assertTrue((diff[45:2661,1]>0).all())
            self.assertTrue((diff[499:1500,0]<-3.66).all())
            self.assertTrue((diff[499:1500,1]>1.21).all())
        self.assertEqual(cases,20)
