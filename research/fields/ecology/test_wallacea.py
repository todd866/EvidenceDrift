from math import comb
import unittest

from wallacea import allocation, repeated, COAST, INLAND


def sample(site, key, phase="C"):
    return [None, site, None, None, None, None, key, -1, None, None, phase]


class Audit(unittest.TestCase):
    def test_allocation(self):
        rows = [sample(COAST, 0, "A")]
        for site, keys in [(INLAND, range(4)), (COAST, range(1, 5)),
                           ("Matja Kuru 1", range(5, 9)), ("Lene Hara", [9])]:
            rows.extend(sample(site, key) for key in keys)
        self.assertEqual(allocation(rows), (2**3*6, comb(13, 4)*comb(9, 4)))

    def test_both_channels(self):
        rows = [sample(COAST, 1), sample(INLAND, 1), sample(INLAND, 1.001)]
        self.assertEqual(repeated(rows), [[0, 1]])
        rows[1][7] -= .001
        self.assertEqual(repeated(rows), [])

    def test_distinct_pairs(self):
        rows = [sample(COAST, 1), sample(INLAND, 2), sample(COAST, 2), sample(INLAND, 1)]
        self.assertEqual(repeated(rows), [[0, 3], [1, 2]])
