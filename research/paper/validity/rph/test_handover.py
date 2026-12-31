from unittest import TestCase
from handover import candidates, histogram, valid_hist, crosscheck


class HandoverTest(TestCase):
    def test_endpoints(self):
        for row,shape,expected in [
            ((105,6.54,1.70,6.17,6.92),(2,6,9),{(81,530)}),
            ((108,7.79,1.83,7.31,8.28),(3,8,10),{(58,452)}),
            ((105,6.84,2.08,6.37,7.30),(1,7,9),{(79,540),(80,547)}),
            ((108,8.10,1.60,7.69,8.50),(4,8,10),{(62,502),(63,510)})]:
            self.assertFalse(crosscheck(*row))
            found=set()
            for n,s,q in candidates(*row):
                witness=histogram(n,s,q,*shape)
                if witness:
                    self.assertTrue(valid_hist(witness,*shape,n,s,q))
                    found.add((n,s))
            self.assertEqual(found,expected)

    def test_median(self):
        self.assertTrue(valid_hist((2,0,2),0,1,2,4,4,8))
        self.assertFalse(valid_hist((2,0,2),0,2,2,4,4,8))
        self.assertIsNone(histogram(4,4,8,0,2,2))
