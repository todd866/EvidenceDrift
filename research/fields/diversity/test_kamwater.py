import unittest
from kamwater import fisher, contrast, older


class Tests(unittest.TestCase):
    def test_exact(self):
        self.assertAlmostEqual(fisher(3,3,0,3),.1)
        self.assertAlmostEqual(fisher(7,14,3,39),fisher(3,39,7,14))

    def test_selection(self):
        self.assertEqual(contrast(7,14,3,39)[1],12)
        self.assertEqual(contrast(7,21,18,54)[1],1)

    def test_bound(self):
        self.assertEqual(older(142,142,13),.5)
        self.assertGreater(older(90,142,13),older(125,142,13))
