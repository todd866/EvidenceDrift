import unittest
from fractions import Fraction as F
import pilot as p


class Pilot(unittest.TestCase):
    def test_exact(self):
        # All three permutations of (2,0,0) among 15 equally likely allocations
        self.assertEqual(p.tests((2,0,0),(2,2,2))[1],F(1,5))
        self.assertEqual(p.tests((1,0,1),(2,2,2))[1],1)
        with self.assertRaises(ValueError):
            p.tests((0,0,0),(2,2,2))

    def test_percent(self):
        self.assertEqual(p.compatible(17,2833,60),[60])
        self.assertEqual(p.compatible(17,2666,60),[])
        self.assertEqual(p.compatible(2,869,60),[23])

    def test_frame(self):
        self.assertEqual(len(p.scenarios('birth')),7)
        self.assertEqual(len(p.scenarios('pregnancy')),6)
        self.assertEqual(len(list(p.network())),8)
