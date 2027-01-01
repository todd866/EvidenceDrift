import unittest
from contemporaries import early, late, gaps, F

class Comparison(unittest.TestCase):
    def test_sums(self):
        self.assertEqual((early,late),(13409,12993))

    def test_extremes(self):
        values=list(gaps())
        self.assertEqual(len(values),16)
        self.assertEqual(min(values), F(9932,70)-F(11092,110))
        self.assertEqual(max(values), F(10928,70)-F(10399,110))
        self.assertEqual(sum(values)/16,F(10430,70)-F(21491,220))
