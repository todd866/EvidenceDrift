from pathlib import Path
from unittest import TestCase
import numpy as np
from browstrain import strain,principal,CORNERS,SPACING


class Stretch(TestCase):
    def test_rigid(self):
        points = CORNERS*SPACING
        u = np.cross([.02,-.1,.04],points)+np.array([3,5,7])
        e = strain(np.zeros(3),SPACING)@u.ravel()
        np.testing.assert_allclose(e,0,atol=1e-14)

    def test_shear(self):
        e = np.zeros((3,6))
        e[:,3:] = np.eye(3)*.06
        np.testing.assert_allclose(principal(e),.03)

    def test_face_differences(self):
        # Independent gradient from opposite face centroids.
        u = np.random.default_rng(42).normal(size=(31,8,3))
        gradient = np.stack([(u[:,CORNERS[:,i]==1].mean(1)-u[:,CORNERS[:,i]==0].mean(1))/s
                             for i,s in enumerate(SPACING)],axis=2)
        eig = np.linalg.eigvalsh((gradient+gradient.transpose(0,2,1))/2)
        e = u.reshape(-1,24)@strain(np.zeros(3),SPACING).T
        np.testing.assert_allclose(principal(e),np.maximum(0,eig[:,[2,0]]*[1,-1]))

    def test_summary(self):
        rows = [line.split() for line in Path(__file__).with_name('browstrain.txt').read_text().splitlines()[1:]]
        self.assertEqual(len(rows),50)
        cases = {}
        for r in rows:
            cases.setdefault(tuple(r[:6]),{})[r[6]] = r
            for i in (8,11):
                self.assertAlmostEqual(float(r[i+2])*float(r[i]),float(r[i+1]),6)
        self.assertEqual(len(cases),10)
        for key,d in cases.items():
            self.assertEqual(set(d),{'whole','shared','front','rear','same'})
            if key[:3]==('1500','0.1','0.5'):
                for j in (10,13):
                    self.assertLess(float(d['shared'][j]),1)
                    self.assertEqual(float(d['whole'][j])>1,key[4]=='10')
        central = cases[('1500','0.1','0.5','38','250','8')]
        b,a = map(int,central['front'][-2:])
        c,d = map(int,central['rear'][-2:])
        self.assertEqual(a-b+c-d-32,17)
