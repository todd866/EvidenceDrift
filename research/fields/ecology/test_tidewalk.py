import os
import unittest
import numpy as np
from tidewalk import kernel, windows, reachable


def brute(h, start, limit):
    at = {start}
    first = np.full(h.shape, float(limit + 1))
    first[start] = -limit
    for t in range(-limit, limit):
        nxt = set()
        for i, j in at:
            if h[i, j] < abs(t + 1):
                continue
            for r, c in ((i, j), (i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if (
                    0 <= r < h.shape[0]
                    and 0 <= c < h.shape[1]
                    and h[r, c] >= max(abs(t), abs(t + 1))
                ):
                    nxt.add((r, c))
                    first[r, c] = min(first[r, c], t + 1)
        at = nxt
    return first


class Tests(unittest.TestCase):
    def setUp(self):
        self.fn = kernel(os.environ["CYCLE_LIB"])

    def test_expanded(self):
        rng = np.random.default_rng(2027)
        for _ in range(150):
            h = rng.integers(-1, 7, (5, 6)).astype(float)
            h[0, 0] = 6
            a = np.full(h.shape, 7.0)
            a[0, 0] = -6
            self.fn(5, 6, h, 6, 1, 0, a)
            np.testing.assert_array_equal(a, brute(h, (0, 0), 6))

    def test_corners(self):
        h = np.eye(2) * 21600
        self.assertFalse(reachable(self.fn, h, (0, 0), 3)[1, 1])

    def test_half_range(self):
        np.testing.assert_allclose(windows([0, 1, 2], 0, 2, 6), [-1, 3, 6])

    def test_reversal(self):
        rng = np.random.default_rng(300)
        for _ in range(50):
            h = np.ascontiguousarray(rng.integers(0, 7, (5, 6)) * 3600.0)
            h[0, 0] = h[-1, -1] = 21600.0
            speed = 0.02
            u = reachable(self.fn, h, (0, 0), speed)
            v = reachable(self.fn, h, (4, 5), speed)
            a = np.full(h.shape, 21601.0)
            a[u] = -21600.0
            self.fn(*h.shape, h, 21600.0, 108 / speed, 1, a)
            self.assertEqual((u & v).any(), a[-1, -1] <= 21600.0)
