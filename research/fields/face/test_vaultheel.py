import unittest
from vaultheel import expected, stratum


class Matching(unittest.TestCase):
    def test_flip(self):
        for f in (.1,.15,.265,.5):
            self.assertEqual(stratum(6,f,.97),stratum(6,1-f,.97))

    def test_boundaries(self):
        self.assertEqual(stratum(1,.5,1),(1,9,3))
        self.assertEqual(stratum(1,.149999,.95),(1,2,2))
        self.assertNotEqual(stratum(1,.1,.97),stratum(2,.1,.97))

    def test_equal_weight_per_lead(self):
        self.assertAlmostEqual(expected([(1,2),(1,1000)]),.501)
        with self.assertRaises(AssertionError):
            expected([(0,0)])
