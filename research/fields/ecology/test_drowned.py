import unittest
from drowned import scenarios

class Inventory(unittest.TestCase):
    def test_all_allocations(self):
        cases=list(scenarios((160,683),(6,122),19,20))
        self.assertEqual(len(cases),420)
        self.assertEqual(min(cases)[1:],(160,703,25,141))
        for gap,a,A,b,B in cases:
            self.assertEqual((a+b,A+B),(185,844))
            self.assertGreater(gap,0)
            for k in range(10):
                for i in range(k+1):
                    # i settlements added later, k-i other records earlier.
                    self.assertGreater(a*(B+i),(b+i)*(A+k-i))
        self.assertLess(160*151,35*703)

    def test_no_unknown(self):
        self.assertEqual(len(list(scenarios((10,20),(9,20),0,0))),1)
