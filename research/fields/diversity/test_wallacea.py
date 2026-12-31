"""Enumerate the cross-product directly using source labels and integer weights."""

import unittest
from io import BytesIO
from subprocess import check_output
from hashlib import sha256
import numpy as np
import openpyxl
from wallacea import URL, PIN


class Choices(unittest.TestCase):
    def test_all_choices(self):
        raw = check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "90", URL])
        self.assertEqual(sha256(raw).hexdigest(), PIN)
        groups = {}
        for row in list(
            openpyxl.load_workbook(BytesIO(raw), data_only=True).active.values
        )[9:54]:
            if row[1]:
                key = row[1]
                groups[key] = []
            names = set(row[3].split(", "))
            deep = bool(names & {"Onge", "Tolean", "Toalean"})
            conv = lambda x: 0 if x == "NA" else round(x * 10**9)
            local = conv(row[10]) + conv(row[17])
            self.assertEqual(deep, local > 0)
            mel = sum(map(conv, row[11:15]))
            groups[key].append((local - mel, 2 * conv(row[14]), deep))
        sums = np.zeros((1, 3), dtype=np.int64)
        for choices in groups.values():
            sums = (sums[:, None, :] + np.array(choices)).reshape(-1, 3)
        print("combinations", len(sums))
        self.assertEqual(len(groups), 14)
        a, b, count = sums.T
        self.assertEqual((count.min(), count.max()), (5, 13))
        self.assertLess((5 * a + b).max(), 0)
        self.assertTrue((a[b == 0] < 0).all())
        crossing = -a[b > 0] / b[b > 0]
        self.assertAlmostEqual(crossing.min(), 0.406967, places=6)
        self.assertAlmostEqual(crossing.max(), 0.972851, places=6)
