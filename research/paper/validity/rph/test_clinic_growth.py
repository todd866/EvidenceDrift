import unittest
from clinic_growth import compare


class Growth(unittest.TestCase):
    def test_direction_and_match_boundary(self):
        r, t = ('A', '1'), ('A', '2')
        row = compare([(r, t)], {r:100,t:125}, {r:100,t:250}, True)
        self.assertEqual(row[6:10], [1.25, 2.5, 2, 125])
        self.assertEqual(compare([(r,t)], {r:99,t:125}, {r:100,t:250}, True)[0], 0)

    def test_missing_is_never_zero_growth(self):
        r, t, z = ('A', '1'), ('A', '2'), ('B', '3')
        row = compare([(r,t),(r,z)], {r:10,t:10,z:10}, {r:11,t:0,z:12}, False)
        self.assertEqual(row[:4], [1,0,1,0])
        self.assertEqual(row[8], '')
