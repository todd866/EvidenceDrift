import unittest
from pathlib import Path
import numpy as np
from hallefixed import forces, readout, grid, CORNERS, SPACING, indices


class Matched(unittest.TestCase):
    def test_patch(self):
        points = np.array([[58,2,2],[18,1,1],[39,1,0],[37,2,1],[48,0,1]])
        f = forces(points,set(map(tuple,points[:4])))
        np.testing.assert_array_equal(f[1::3].sum(1),[1,1,.5,.5,0])
        np.testing.assert_array_equal(indices(points,{(18,1,1),(58,2,2)}),[1,0])

    def test_combine_before_diagonalising(self):
        p = np.array([[1.,0,0],[.5,.5,0],[.25,.25,.5]])
        u = (CORNERS*SPACING).ravel()
        basis = np.stack([u,-u,2*u],axis=1)
        result = readout(basis,np.arange(24)[None,:],[0],p)
        np.testing.assert_allclose(result,[1,0,1],atol=1e-12)

    def test_splits(self):
        p,_ = grid(20)
        self.assertEqual(len(np.unique(p,axis=0)),231)
        np.testing.assert_allclose(p.sum(1),1)
        self.assertTrue((p>=0).all())

    def test_reductions(self):
        lines = Path(__file__).with_name('hallefixed.txt').read_text().splitlines()
        def counts(label):
            return [list(map(int,l.split('reductions ')[1].split(' all')[0].split()))
                    for l in lines if l.startswith(label+' reductions ')]
        self.assertEqual(counts('movement'),[[231]*3]*2)
        self.assertEqual(counts('fixed'),[[227,228,220],[192,195,54]])
        self.assertEqual(counts('own rear'),[[231]*3,[231,231,179]])
        stages = [l for l in lines if l.startswith('640 matched,')][-1]
        self.assertIn('sizes 33 76 83 95 wins 54 119 139 179 switches 65 20 40',stages)
