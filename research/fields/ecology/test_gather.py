import unittest
from fractions import Fraction as Q
from itertools import product

from gather import polynomial, rate


class Tests(unittest.TestCase):
    def test_cells(self):
        a, b = (6, 20, 11, 23), (5, 13, 3, 12)
        self.assertEqual(polynomial(a, b), (-22, 40, 63))
        self.assertEqual(rate(a, Q(1)), Q(17, 43))
        self.assertEqual(rate(b, Q(0)), Q(5, 13))
        for i in range(101):
            q = Q(i, 100)
            self.assertEqual(rate(a, q) > rate(b, q), i >= 36)

    def test_cross_product(self):
        cells = [(i, 2, j, 3) for i in range(3) for j in range(4)]
        for a, b, q in product(cells, cells, [Q(0), Q(1, 3), Q(1)]):
            gap = (rate(a, q) - rate(b, q)) * (a[1] + q * a[3]) * (b[1] + q * b[3])
            self.assertEqual(gap, sum(c * q**i for i, c in enumerate(polynomial(a, b))))

    def test_direct_count(self):
        import csv
        import os
        from pathlib import Path

        if not os.getenv("GATHER_DATA"):
            self.skipTest("requires original matrices")
        from locations import locations

        root = Path(os.environ["GATHER_DATA"])
        frame, _ = locations(root)
        d = {}
        with (root / "data.csv").open() as stream:
            for row in csv.DictReader(stream):
                if row["Var_ID"] in {"B009", "B004", "B036", "B032"}:
                    d.setdefault(row["Soc_ID"], {})[row["Var_ID"]] = row["Code_ID"]
        totals = [[0] * 4, [0] * 4]
        for name, row in d.items():
            if row["B009"] != "B009-2" or row["B004"] != "B004-3":
                continue
            j = int(frame.loc[name, "km"] > 25)
            k = 0 if int(row["B036"].split("-")[1]) >= 3 else 2
            totals[j][k + 1] += 1
            totals[j][k] += int(row["B032"].split("-")[1]) >= 4
        self.assertEqual(totals, [[6, 20, 11, 23], [5, 13, 3, 12]])
