import unittest
from who_version import invert, difference


class WhoVersion(unittest.TestCase):
    def test_endpoints_reverse_and_half_up(self):
        self.assertEqual(invert((77,32,184)),(130,54,313))
        with self.assertRaises(ValueError):
            invert((77,0,184))

    def test_difference_not_relative_risk(self):
        self.assertEqual(round(difference(200,185)),116)
        self.assertEqual(difference(200,100),0)
        self.assertLess(difference(20,47),0)
