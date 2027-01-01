import unittest
from itertools import combinations
from hiddenreturn import masks, combine, stats, counts, independent, matched, error


class Missing(unittest.TestCase):
    def setUp(self):
        self.arcs = {(0,1):{1,2},(1,0):{2,3},(0,2):{2},(2,0):{3},(2,1):{1}}

    def test_direct(self):
        for k in range(4):
            expected = []
            for keep in combinations([1,2,3],k):
                found = {key for key,v in self.arcs.items() if v.intersection(keep)}
                pairs = {tuple(sorted(key)) for key in found}
                both = sum((a,b) in found and (b,a) in found for a,b in pairs)
                partial = sum((a,b) in self.arcs and (b,a) in self.arcs for a,b in pairs)-both
                expected.append((1,len(pairs),both,partial))
            self.assertEqual(counts(self.arcs,k),tuple(map(sum,zip(*expected))))

    def test_bitsets(self):
        rows = masks(self.arcs)
        a,b = combine(rows)
        self.assertEqual(stats(rows,a&b),(3,2,0))
        self.assertEqual(stats(rows[:1],a&b),(2,0,1))

    def test_visibility(self):
        arcs = {(0,1):{1},(1,0):{1},(1,2):{2}}
        self.assertEqual(independent(arcs,1),(1.25,0.25))
        self.assertEqual(counts(arcs,1),(2,2,1,0))

    def test_median(self):
        dist = {20:[(5,2),(5,5),(5,9),(6,2)]}
        self.assertEqual(error(dist),(7,4))
        self.assertEqual(matched(dist),(20,5,2,9,3,3))
