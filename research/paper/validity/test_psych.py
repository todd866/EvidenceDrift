import itertools,unittest
from psych import overlap,interval

class TestPsych(unittest.TestCase):
    def test_all_tables(self):
        for n in range(9):
            possible={}
            for x,u,v in itertools.product(range(n+1),repeat=3):
                if x+u+v<=n:
                    possible.setdefault((x+u,x+v),set()).add(x)
            for (a,b),xs in possible.items():
                lo,hi=overlap(a,b,n)
                self.assertEqual(xs,set(range(lo,hi+1)))
    def test_panda(self):
        self.assertEqual(overlap(169,266-94,324),(17,169))
        self.assertEqual(overlap(164,285-91,329),(29,164))
        with self.assertRaises(ValueError):overlap(10,2,9)
    def test_ect(self):
        self.assertEqual(interval(41,45),(91.11,79.27,96.49))
        self.assertEqual(interval(41,152)[0],26.97)
