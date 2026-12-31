from itertools import product,combinations,combinations_with_replacement
from unittest import TestCase
from block_audit import bounds,F,law,Counter,profiles


class Randomisation(TestCase):
    def test_independent_count(self):
        # Direct enumeration of all 6^5 allocations, no convolution.
        pairs=list(combinations(range(4),2))
        for ms in combinations_with_replacement(range(5),5):
            if sum(ms)!=10:
                continue
            direct=Counter(sum(int(i<m)+int(j<m) for (i,j),m in zip(blocks,ms))
                           for blocks in product(pairs,repeat=5))
            self.assertEqual(law(ms),direct)

    def test_bound(self):
        self.assertEqual(bounds(10,7,3),(9,F(1,12),F(151,648)))
        self.assertEqual(bounds(10,3,7),bounds(10,7,3))
        self.assertEqual(bounds(10,0,3),(2,F(1,6),F(1,4)))
        self.assertEqual(bounds(10,1,7),(4,F(1,72),F(5,144)))

    def test_support(self):
        self.assertEqual(bounds(10,0,0),(1,1,1))
        self.assertEqual(bounds(10,10,0),(1,F(2,7776),F(2,7776)))
        self.assertEqual(len(list(profiles(10,7,3,20))),1)
        for args in [(9,7,3),(10,11,0),(10,0,-1),(10,3,7,3)]:
            with self.assertRaises(ValueError):
                bounds(*args)

    def test_block_query(self):
        rows=list(profiles(10,1,6))
        self.assertEqual(len(rows),5)
        for ms,p in rows:
            self.assertEqual(p<F(1,20),0 in ms and 3 in ms)
        for j in (0,3):
            self.assertTrue(any(len({p<F(1,20) for ms,p in rows if (j in ms)==v})>1
                                for v in (False,True)))
