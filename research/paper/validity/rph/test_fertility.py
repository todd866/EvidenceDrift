from unittest import TestCase
import numpy as np
from fertility import distribution, recover, permutations


class Fertility(TestCase):
    def test_orientation_and_scale(self):
        tri = [[(2,1,4)]]
        first,score = distribution(tri,1,power=14)
        self.assertAlmostEqual(score[1],97.5,places=2)
        np.testing.assert_allclose(first,score,atol=.02)
        np.testing.assert_allclose(distribution(tri,-1)[1],100-score)

    def test_anchor(self):
        # Coherent contrasts and equal contrast variances.
        tri = [[(2,1,4)],[(4,2,8),(2,1,4)]]
        for ref in (1,2):
            np.testing.assert_allclose(distribution(tri,1,ref,power=9)[1],
                                       distribution(tri,1,0,power=9)[1])
        with self.assertRaises(ValueError):
            recover([[]])

    def test_pairings(self):
        for control,treated,printed in [((70,121),(69,124),1.024),
                                        ((89,121),(82,124),.827)]:
            a,b,c,d = permutations(control,treated)
            self.assertAlmostEqual(a*b,1)
            self.assertAlmostEqual(c*d,1)
            self.assertEqual([round(x,3)==printed for x in (a,b,c,d)],
                             [False,False,True,False])
