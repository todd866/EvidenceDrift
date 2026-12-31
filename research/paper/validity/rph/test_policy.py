"""Recheck published margins, the consequences of changing denominators and retrieval."""

import csv
import importlib.util
import itertools
import unittest
from collections import Counter
from pathlib import Path

import policy as p
from joint import bounds
from screen import abstract_hit, title_hit


class PolicyTests(unittest.TestCase):
    def test_replay_against_exhaustive_small_tables(self):
        for n in range(6):
            cells = [v for v in itertools.product(range(n+1), repeat=4) if sum(v) == n]
            for a, b in itertools.product(range(n+1), repeat=2):
                for x, y in [(0, 0), (1, 0), (0, 1), (2, 1)]:
                    want = [(u, v) for z, u, v, _ in cells if z+u == a and z+v == b
                            and z >= x and v >= y]
                    actual = p.Replay(n, a, b, x, y)
                    if want:
                        self.assertEqual(sorted(want), list(actual.switches()))
                    else:
                        with self.assertRaises(ValueError):
                            list(actual.switches())

    def test_reclassification(self):
        self.assertEqual(p.minimum_changes((p.COMPOSITE, p.OTHER)), (53, 62))
        self.assertEqual(p.minimum_changes((p.ICU, p.NON_ICU, p.OTHER)), (68, 77))
        self.assertEqual(p.minimum_changes((p.HIGH_RISK, p.OTHER)), (101, 110))
        self.assertEqual(list(p.SURGERY.switches()), [(i+12, i) for i in range(19)])

    @unittest.skipUnless(importlib.util.find_spec("scipy"), "requires scipy.optimize.milp")
    def test_extrema(self):
        self.assertEqual(bounds(False), (161, 1439))
        self.assertEqual(bounds(True), (211, 1335))

    def test_us(self):
        result = p.hits()
        self.assertEqual(result["net_losses"], (15, 62))
        self.assertEqual(result["excluded"], (47, 1910))
        self.assertEqual(result["replay_volume"], (811, 39827))
        self.assertEqual(result["observed_capture"], (556, 1475))
        self.assertEqual(result["replay_capture"], (494, 1428))
        pairs = set(p.Replay(1428, 509, 494).switches())
        self.assertTrue({(25, 10), (50, 35)} <= pairs)
        self.assertLess(p.paired_p(25, 10), .05)
        self.assertGreater(p.paired_p(50, 35), .05)

    def test_stavanger(self):
        actual = {k: tuple(round(x, 3) for x in p.comparison(*v))
                  for k, v in p.NORWAY.items()}
        self.assertEqual(actual, {
            "over_called": (.958, .801), "over_registry": (.704, .008),
            "under_severe": (2.523, .005), "under_registry": (2.512, .002),
            "correct": (1.202, .193),
        })
        self.assertLess(35/183, 166/585)
        self.assertGreater((35+40)/183, 166/585)

    def test_wollongong(self):
        self.assertEqual(list(p.scan_splits()), [(12, 12)])
        d = p.outcomes()
        self.assertEqual(d["surgical_review"], [-21.796, -33.092, -9.589])
        self.assertEqual(d["missed_injury"], [-.7, -5.555, 2.676])
        self.assertEqual(d["unplanned_return"], [-2.237, -8.958, 2.99])
        self.assertLess(d["return_missing_extremes"][0], 0)
        self.assertGreater(d["return_missing_extremes"][1], 0)

    def test_screen(self):
        self.assertTrue(title_hit("Changes to trauma activation"))
        self.assertTrue(abstract_hit("Before and after changing the criteria"))
        self.assertFalse(abstract_hit("Study of post-discharge care"))
        with Path(__file__).with_name("screen.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len({r["pmid"] for r in rows}), 104)
        self.assertEqual(Counter(r["route"] for r in rows), {"title": 63, "abstract": 41})
        self.assertEqual(Counter(r["review"] for r in rows),
                         {"keep": 23, "other": 70, "uncertain": 7, "no-abstract": 4})
        self.assertEqual(sum(r["mortality_or_survival_in_abstract"] == "yes" for r in rows), 12)
        self.assertEqual({r["pmid"] for r in rows if r["review"] == "keep" and r["gemini"] != "YES"},
                         {"32684019"})
