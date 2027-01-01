import unittest
from surdud import np, T, bracket, order


class Tests(unittest.TestCase):
    def test_reflection(self):
        for shared in (0,3,4.5):
            p = bracket((58,5),(62,5),shared)
            np.testing.assert_allclose(p,p[::-1],atol=1e-14)
            self.assertAlmostEqual(p@T,60)
            self.assertAlmostEqual(order(p,p),.5)

    def test_direction(self):
        a,b = np.array([0.,1.]),np.array([1.,0.])
        self.assertEqual(order(a,b),1)
        self.assertEqual(order(b,a),0)

    def test_tight_bracket(self):
        p = bracket((40,.1),(60,.1))
        self.assertAlmostEqual(p@T,50)
        self.assertGreater(p[(T>=39)&(T<=61)].sum(),.9999)
