import unittest,itertools
from stroke_mood import check,union

class TestStrokeMood(unittest.TestCase):
    def test_enumerate(self):
        for n in range(5):
            groups={}
            for sets in itertools.product(range(1<<n), repeat=3):
                key=tuple(k.bit_count() for k in sets)
                groups.setdefault(key,set()).add((sets[0]|sets[1]|sets[2]).bit_count())
            for k,seen in groups.items():
                lo,hi=union(k,n)
                self.assertEqual(seen,set(range(lo,hi+1)))
    def test_discrepancies(self):
        self.assertEqual([round(v,2) for v in check(93,2956,41,2951)],[1.76,1.,2.51])
        self.assertEqual([round(v,2) for v in check(55,2956,48,2951)],[.23,-.43,.9])
