from collections import Counter
from itertools import product, combinations
import os
import unittest
import whalereach as w


class Reach(unittest.TestCase):
    def test_histogram(self):
        r = {k: (0, 0, k % 3) for k in range(7)}
        g = {k: k // 4 for k in r}
        hit = {0, 1, 6}
        direct = Counter(
            sum(r[k][2] for k in a + b)
            for a, b in product(combinations(range(4), 2), combinations(range(4, 7), 1))
        )
        self.assertEqual(w.distribution(r, g, hit, 2), direct)

    @unittest.skipUnless(os.getenv("REACH_PDF"), "use replay_whalereach.sh")
    def test_report(self):
        r, g, s = w.read(os.environ["REACH_PDF"])
        hit = r.keys() & s
        self.assertEqual(len(s), 53)
        self.assertEqual(w.summary(r, hit)[:-1], (61, 19, 13333, 6323, 12598, 10970))
        north = {k for k in r if g[k] in w.NORTH}
        self.assertEqual(len(north), 13)
        self.assertTrue(north <= hit)
        self.assertEqual(w.mass(r, hit - north - {"Bethel"}), 480)
        self.assertEqual(r["Bethel"][2], 1520)
        hist = w.distribution(r, g, hit, 2)
        self.assertEqual(hist.total(), 3 * 3 * 91 * 11)
        self.assertEqual(sum(v for k, v in hist.items() if k >= 10970), 13)
        self.assertEqual(sum(v for k, v in hist.items() if k > 12598), 0)
