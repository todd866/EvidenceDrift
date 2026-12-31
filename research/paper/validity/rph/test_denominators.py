"""Reconcile aggregate constraints, including independent checks on point estimates."""

import csv
import re
import unittest
import xml.etree.ElementTree as et
from fractions import Fraction as F

import older as o
from comparisons import matched_pairs, reference, sweden, us_rates
from forward import context
from graph import ROOT


class TestPerth(unittest.TestCase):
    def test_eligibility(self):
        self.assertEqual(o.eligible_range(), (763, 1299))
        self.assertEqual((o.ELIGIBLE - 1299, o.ELIGIBLE - 763), (714, 1250))
        self.assertEqual(o.N, 2549)
        self.assertEqual(124 + 307 - o.D, 1)

    def test_retain_stricter_threshold(self):
        for group, deaths in o.possible_severity():
            uncalled = o.N - sum(o.CALL)
            d = o.D - o.DEAD_CALLED
            self.assertEqual(uncalled - group[0], 602)
            self.assertEqual(o.ELIGIBLE - sum(o.CALL) - group[0], 66)
            self.assertEqual(d - deaths[0], 177)
            self.assertEqual(d - sum(deaths[:2]), 69)
            self.assertGreaterEqual(o.N - o.ELIGIBLE, d)

    def test_direct_standardisation(self):
        size, bounds = o.age_bounds()
        self.assertEqual(size, 15043)
        self.assertEqual([o.pct(v) for v, _ in bounds], [3.1584, 5.3362])
        for value, group in bounds:
            self.assertEqual(sum(group), 230)
            self.assertEqual(
                value,
                sum(
                    F(n, 2549) * (F(x, a) - F(d - x, n - a))
                    for x, n, a, d in zip(group, o.AGE, o.CALL, o.DEAD, strict=True)
                ),
            )
        for weights in (o.CALL, (422, 483, 345)):
            _, ((low, _), (high, _)) = o.age_bounds(weights=weights)
            self.assertLess(low, 0)
            self.assertGreater(high, 0)
        self.assertEqual(list(map(o.pct, o.sensitivity())), [3.0561, 5.447])
        self.assertAlmostEqual(float(o.exact_age()), 0.00626734041936, places=12)

    def test_nine_cell_reversal(self):
        self.assertEqual(
            list(o.possible_severity()),
            [((648, 1093, 808), (23, 108, 299)), ((648, 1094, 807), (23, 108, 299))],
        )
        lean = (ROOT / "Older.lean").read_text()
        for key, name, expected in (
            ("lower", "lo", [-2.6994, -2.7283]),
            ("higher", "hi", [1.6383, 1.6124]),
        ):
            cells = lean.split("def " + name + " : List Group :=")[1].split("]")[0]
            actual = [
                tuple(int(x) for x in s.split(","))
                for s in re.findall(r"⟨([0-9,]+)⟩", cells)
            ]
            self.assertEqual(
                actual, list(zip(o.TOTAL, o.DEATHS, *o.WORLDS[key], strict=True))
            )
            for alt in (0, 1):
                diffs, value = o.witness(key, alt)
                self.assertTrue(all(d * value > 0 for d in diffs))
                self.assertEqual(o.pct(value), expected[alt])

    def test_stavanger_controls(self):
        pairs = list(matched_pairs())
        self.assertEqual([x[2] for x in pairs], [(59, 56), (58, 56), (51, 51)])
        self.assertTrue(all(rate > 0 and p * 3 < 7.3e-7 for _, _, _, rate, p in pairs))
        self.assertEqual(
            reference("EC"), [(244, 313, 845, 1071), (257, 313, 743, 1071)]
        )
        self.assertEqual(reference("E"), [(87, 132, 869, 1252), (88, 132, 755, 1252)])

    def test_signs_and_partitions(self):
        (f, g), (h, i) = sweden()
        self.assertLess(f, h)
        self.assertGreater(g, i)
        self.assertEqual((205 - 102) + 47, 150)
        self.assertEqual(163 - 150, 13)
        self.assertEqual((144 - 104) + 39, 79)
        (young, _, y), (old, _, z) = us_rates()
        self.assertLess(young, old)
        self.assertGreater(min(y), max(z))
        self.assertEqual(4104875 - 3351788 - 290697 - 213610, 248780)
        self.assertEqual(13711 + 3426, 17137)
        self.assertEqual(4104875 + 847841, 4952716)

    def test_forward_graph(self):
        with (ROOT / "forward.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 46)
        self.assertEqual(len({x["citing_pmid"] for x in rows}), len(rows))
        self.assertEqual(sum(bool(x["pmcid"]) for x in rows), 19)
        self.assertEqual(sum(x["xml_status"] == "body_link" for x in rows), 16)
        self.assertEqual(sum(x["xml_status"] == "reference_only" for x in rows), 1)
        self.assertTrue(
            {"38324199", "35279093", "31774698"}
            <= {x["citing_pmid"] for x in rows if x["xml_status"] == "body_link"}
        )
        r = et.fromstring(
            '<article><body><p><xref rid="a b"/></p></body><back><ref id="b">10.1186/1752-2897-6-9<xref rid="b"/></ref></back></article>'
        )
        self.assertEqual(context(r), ("b", 1))
        r.find("body").clear()
        self.assertEqual(context(r), ("b", 0))


if __name__ == "__main__":
    unittest.main()
