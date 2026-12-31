from precision import fits, forced, score
import unittest


class TestPrecision(unittest.TestCase):
    def test_assignment(self):
        self.assertEqual(forced([{1,2},{1,2},{0,2}]), {2:0})
        with self.assertRaises(ValueError):
            forced([{0},{0}])

    def test_coarsened_source(self):
        row = (135,78,.098172,.142305)
        self.assertFalse(fits(*row,5))
        self.assertTrue(fits(*row,5,6))
        self.assertEqual(score([row],5), (1,1,0,"NA",0,0))

    def test_duplicate(self):
        row = (309,56,.1180624,.1453017)
        self.assertEqual(score([row,row],7), (2,0,0,0,0,2))
        self.assertTrue(fits(56,309,-.1180624,.1453017,7))
        self.assertFalse(fits(297,48,.1180624,.1453017,7))


if __name__ == '__main__':
    unittest.main()
