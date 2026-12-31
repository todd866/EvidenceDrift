import unittest
from collections import defaultdict
from pathlib import Path

import numpy as np
from transfer import edits, onset, overlap


class Transfer(unittest.TestCase):
    def test_onset(self):
        for pair in [[(3, 4), (0, 12)], [(0, 12), (3, 4)]]:
            self.assertEqual(onset(pair, 13, 0, None), 12-np.sqrt(600))

    def test_shift(self):
        ray = np.array([[0, 0, 0], [0, 0, 0], [19, 19, -19]])
        np.testing.assert_equal(edits(ray, 19), [[2, 2, 0], [0, 0, 4]])
        self.assertEqual(overlap([(ray, None)], 0), 0)
        self.assertEqual(overlap([(ray, None)], -12), 0)
        self.assertEqual(overlap([(np.array([[0], [12], [0]]), None)], 0), 1)

    def test_mixture(self):
        bands = defaultdict(dict)
        for line in Path(__file__).with_name("transfer.txt").read_text().splitlines():
            if line.startswith("aim "):
                _, name, ht, h, count, upper, lower = line.split()
                bands[name, ht][int(h)] = round(1e5*(float(upper)-float(lower)))
        self.assertEqual(len(bands), 8)
        for (name, ht), values in bands.items():
            self.assertEqual(sorted(values), list(range(-12, 13, 4)))
            gain = values[8]+values[12]
            loss = gain-sum(values.values())
            self.assertGreater(min(values[8], values[12]), 1)
            if name == "atlas":
                self.assertLess(loss, -5)
                continue
            p = 2*loss/(5*gain+2*loss)
            self.assertTrue(.752 < p < .864)
            if (name, ht) == ("CT1500", "25"):
                self.assertEqual((gain, loss), (547766, 7515956))
