import os
from pathlib import Path
import unittest
from itertools import product
import numpy as np
import refuge


class RefugeTest(unittest.TestCase):
    def test_sequences(self):
        q = np.array(list(product([False, True], repeat=12))).reshape(-1, 1, 4, 3)
        for h in range(1, 4):
            o, c = refuge.viable(q, h)
            for t in range(4 - h):
                np.testing.assert_array_equal(o[:, :, t], q[:, :, 0, t])
                np.testing.assert_array_equal(
                    c[:, :, :, t],
                    ~np.logical_or.reduce([q[:, :, 1:, t + i] for i in range(h)]),
                )
        for row, f in zip(q[:, 0, :, 0], refuge.failures(q)[:, 0, 0]):
            o, w, e, c = map(int, row)
            self.assertEqual(
                list(f), [o, o * w * e, o * c * (w + e) / 2, o * w * e * c]
            )

    def test_windows(self):
        a = refuge.read(Path(os.environ["REFUGE_DATA"]))
        q, _ = refuge.measure(a)
        for t, expected in enumerate([[226, 72, 24, 24], [224, 67, 9, 19]]):
            counts = [0] * 4
            for row in q[:, t]:
                for y in range(42):
                    if not row[0, y]:
                        continue
                    counts[0] += 1
                    hosts = row[1:, y : y + 3]
                    if any(not any(r) for r in hosts[:2]):
                        counts[1] += 1
                    elif not any(hosts[2]):
                        counts[2] += 1
                    elif all(not all(yr) for yr in hosts.T):
                        counts[3] += 1
            self.assertEqual(counts, expected)
