import unittest
from itertools import product
from statistics import stdev
from toolrank import triples


class Reconstruction(unittest.TestCase):
    def test_rounding(self):
        for m,s in [(847,158),(931,87),(639,481),(111,127)]:
            check = set()
            for v in product(range(25),repeat=3):
                if round(sum(v)*100/72,1)==m/10 and round(stdev(v)*100/24,1)==s/10:
                    check.add(tuple(sorted(v)))
            self.assertEqual(list(triples(m,s)),sorted(check))
            self.assertEqual(len(check),1)

    def test_group_means(self):
        # Independent check from the two relationship averages.
        def counts(m):
            return [x for x in range(145) if round(x*100/144,1)==m]
        self.assertEqual(counts(88.9),[128])
        self.assertEqual(counts(37.5),[54])
        self.assertEqual(128+54-176,6)
