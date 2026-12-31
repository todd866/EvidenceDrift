import unittest
from pool_units import totals,variants,estimates


class Units(unittest.TestCase):
    def test_arm_order(self):
        self.assertEqual(totals([66,13,93,22,37,10,34,20]),(65,230))
        self.assertEqual(totals([58,12,87,20,34,9,31,18]),(59,210))
        with self.assertRaises(ValueError):
            totals([1,2])

    def test_variants(self):
        runs=dict(variants(list(range(7)),10,20))
        self.assertEqual(runs['delivery and omit embryo'],[10,1,2,3,4,6])
        self.assertEqual(runs['omit both'],[1,2,3,4,6])
        self.assertEqual(runs['thaw'][0],20)
        normal,small=estimates([(65,103,230,294),(53,101,49,70)])
        self.assertTrue(small[1]<normal[1]<normal[2]<small[2])

    def test_pairing(self):
        from pool_units import successes
        from itertools import product
        for n in range(1,7):
            for d in range(n+1):
                observed=[set() for _ in range(n+d+1)]
                for state in product(*([range(3)]*d+[range(2)]*(n-d))):
                    observed[sum(state)].add(sum(v>0 for v in state))
                for y,values in enumerate(observed):
                    self.assertEqual(set(successes(n,n+d,y)),values)
