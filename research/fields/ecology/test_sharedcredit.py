import os
import unittest
from sharedcredit import F, capacity, partitions, frontier, read, classify, median
from catchtiming import directions


class Agreements(unittest.TestCase):
    def test_partitions(self):
        plans = list(partitions(tuple(range(7))))
        self.assertEqual(len(set(plans)), 877)
        for p in plans:
            self.assertEqual(sorted(sum(p, ())), list(range(7)))

    def test_cycle(self):
        rows = [(1, -1, 0), (0, 1, -1), (-1, 0, 1)]
        self.assertEqual(capacity(rows, (0, 1, 2), F(1, 2)), 3)
        self.assertEqual(capacity(rows, (0, 1, 2), F(1, 2), True), 0)
        self.assertEqual(capacity(rows, (0, 1, 2), F(49, 100)), 0)
        self.assertEqual(list(frontier(rows, F(1, 2)))[-1], (3, (3, 0), (0, 3)))

    @unittest.skipUnless(os.getenv("TIMING_DIR"), "use replay for source checks")
    def test_direct_witnesses(self):
        rows = classify(
            read([os.path.join(os.environ["TIMING_DIR"], p + ".pdf") for p in "by"]),
            median,
        )
        active = tuple(i for i, c in enumerate(zip(*rows)) if {1, -1} <= set(c))
        self.assertEqual(active, tuple(range(6)))
        self.assertEqual(sum(min(r[:6].count(1), r[:6].count(-1)) for r in rows), 19)
        pairs = []
        for i in active:
            for j in active[:i]:
                a, b = directions(rows, i, j)
                if min(a, b) > 0 and 3 * (a + b + min(a, b)) >= 17:
                    pairs.append((j, i))
        self.assertEqual(pairs, [(1, 2), (1, 3)])

        def check(group, events, count):
            self.assertEqual(len(events), count)
            used = set()
            for t, i, j in events:
                self.assertEqual((rows[t][i], rows[t][j]), (1, -1))
                for u in (i, j):
                    self.assertIn(u, group)
                    self.assertNotIn((t, u), used)
                    used.add((t, u))
            for u in group:
                a = sum(i == u for _, i, j in events)
                b = sum(j == u for _, i, j in events)
                self.assertTrue(min(a, b) > 0 and 3 * (2 * a + b) >= 17)

        check(
            (0, 2, 5),
            [
                (1, 2, 5),
                (3, 2, 0),
                (4, 0, 5),
                (5, 2, 5),
                (7, 0, 5),
                (10, 0, 2),
                (11, 0, 5),
                (14, 5, 0),
                (16, 2, 0),
            ],
            9,
        )
        check(
            (1, 3, 4),
            [
                (0, 3, 4),
                (2, 1, 3),
                (3, 3, 4),
                (7, 1, 4),
                (8, 1, 4),
                (10, 1, 3),
                (13, 1, 3),
                (15, 4, 1),
                (16, 3, 1),
            ],
            9,
        )
        check(
            active,
            [
                (0, 3, 4),
                (1, 4, 5),
                (2, 1, 2),
                (3, 2, 1),
                (3, 3, 0),
                (4, 0, 4),
                (5, 1, 5),
                (7, 0, 4),
                (7, 1, 5),
                (8, 1, 3),
                (10, 0, 2),
                (10, 1, 3),
                (11, 0, 1),
                (13, 1, 3),
                (14, 2, 4),
                (14, 5, 3),
                (15, 4, 5),
                (16, 2, 1),
                (16, 3, 0),
            ],
            19,
        )
