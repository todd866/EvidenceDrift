from itertools import permutations
from unittest import TestCase
import numpy as np
from rank_bounds import rank_limits, ranks, contrast, estimates, PANELS


class RankBounds(TestCase):
    def test_sharp(self):
        vals = PANELS["A"][-1]
        np.testing.assert_allclose(rank_limits(vals,2,1,0),(.835,.921))
        np.testing.assert_allclose(rank_limits(vals,2,1),(.8335,.9225))
        with self.assertRaises(ValueError):
            rank_limits([10.,10.,10.],0,1)

    def test_point_masses(self):
        for scores in permutations([0,50,100]):
            expected = float(scores[1]>scores[0])
            np.testing.assert_allclose(rank_limits(scores,1,0,0),(expected,expected))

    def test_star(self):
        m = [0,113.,144.,39.]
        se = [0,47/1.96,39/1.96,85/1.96]
        self.assertAlmostEqual(sum(ranks(m,se)),200)
        self.assertAlmostEqual(contrast(m,se,2,1)[3],.3198,places=4)
        self.assertLess(contrast(m,se,2,3)[3],.05)

    def test_red_readout(self):
        im = np.full((460,640,3),255,dtype=np.uint8)
        for y,l,m,r in [(153,177,224,271),(350,217,255,295),(443,65,150,235)]:
            im[y,l:r+1,1:] = 0
            im[y-2:y+3,m:m+2,1:] = 0
        _,means,se = estimates(im,"A")
        self.assertAlmostEqual(contrast(means,se,2,1)[3],.3198,places=4)
