import unittest
from itertools import product

from diverphase import ceiling, counts, dose, joint, loss, squared


class Proxies(unittest.TestCase):
    def test_bounds(self):
        for n in range(2, 13):
            for x, y in product(range(1, n), repeat=2):
                v = [
                    squared(n, x, y, k) for k in range(max(0, x + y - n), min(x, y) + 1)
                ]
                self.assertEqual(max(v), ceiling(n, x, y))

    def test_phase(self):
        self.assertEqual(counts(b"0101", b"0111"), (4, 2, 3, 2))
        self.assertEqual(dose(b"0101101100"), [1, 1, 1, 2, 0])

    def test_unseen(self):
        self.assertEqual(loss({1: (8, 4)}, {2: (4, 1)}), (1, 1, 4))

    def test_held(self):
        rows = [[b"0011", b"0011", b"0101", b"0000"]] * 3
        self.assertEqual(joint(rows), (1, 1, 0))
        self.assertEqual(joint([rows[0], [b"1100", *rows[1][1:]]]), (0, -3, 0))
