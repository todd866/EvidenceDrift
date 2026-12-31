import unittest
from itertools import permutations
from pneuma import counts, orders, masks, fixed


class Pneuma(unittest.TestCase):
    def test_strict_orders(self):
        # For integer bounds, scale by n+1 and place each rank at its
        # earliest grid point, leaving one step for each strict increase.
        for lo, hi in [([0,2,1,2], [0,4,2,5]), ([0,1,1], [1,1,2]),
                       ([0,0,1], [0,0,2]), ([1,1,1], [3,3,3])]:
            n = len(lo)
            expected = set()
            for order in permutations(range(n)):
                t = -1
                for i in order:
                    t = max(t+1, lo[i]*(n+1))
                    if t > hi[i]*(n+1):
                        break
                else:
                    expected.add(order)
            self.assertEqual(set(orders(lo, hi)), expected)

    def test_bit_score(self):
        xs = list(permutations(range(4)))
        codes = masks([0]*4, [1]*4)
        for x, i in zip(xs, codes, strict=True):
            for y, j in zip(xs, codes, strict=True):
                a, b = ([z.index(k) for k in range(4)] for z in [x, y])
                self.assertEqual(counts(a, b, range(4))[1], (i^j).bit_count())

    def test_touch(self):
        self.assertEqual(fixed([1,3], [0,10], 1, 25), (0,0,1))
        self.assertEqual(fixed([1,4], [10,0], 1, 25), (0,1,0))
        self.assertEqual(fixed([1,4], [0,10], 1, 25), (1,0,0))
