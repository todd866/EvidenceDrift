from pathlib import Path
import os, unittest
from bachoflint import read, overlap, L, N


class Checks(unittest.TestCase):
    def test_bounds(self):
        for n in range(1, 20):
            for e in range(n + 1):
                for p in range(n + 1):
                    feasible = [
                        x for x in range(n + 1) if min(e - x, p - x, n - e - p + x) >= 0
                    ]
                    self.assertEqual(overlap(n, e, p), (min(feasible), max(feasible)))

    def test_source_rows(self):
        _, (m, _), (tools, _), _ = read(Path(os.environ["FLINT_DIR"]))
        for k in L + N:
            outside = sum(
                m[k][c] for c in "A0 A1 A2 B B/C C G2 G3 N1-2 N1-3c N1-J/K N1-K".split()
            )
            self.assertEqual(m[k]["Total"] - outside, tools[k]["Total"])

    def test_totals(self):
        plotted, (m, t), (tools, u), geo = read(Path(os.environ["FLINT_DIR"]))
        self.assertEqual(sum(r[2] for r in plotted), 2424)
        self.assertEqual(sum(tools[k]["Total"] for k in L + N), 1008)
        self.assertEqual(sum(geo[k]["total"] for k in L + N), 1061)
        self.assertEqual(
            sum(geo[k].get("Primary", 0) + geo[k].get("Subprimary", 0) for k in L + N),
            108,
        )
