import unittest
from fractions import Fraction

from evaluation.answer_score import classify, compare, parse
from evaluation.appraisal import ROWS, band, counts
from evaluation.kidney_answers import abstract
from evaluation.kidney_retrieval import panel, rankings


class TestAppraisal(unittest.TestCase):
    def test_bands(self):
        self.assertEqual(len(ROWS), 13)
        self.assertTrue(all(l <= 100 <= h and l <= p <= h for _, p, l, h in ROWS))
        self.assertEqual(
            [
                counts(ROWS, Fraction(k, 100))["intervals"]
                for k in [110, 120, 125, 130, 150, 200, 232]
            ],
            [0, 0, 2, 5, 10, 10, 13],
        )
        self.assertEqual(band(83, 120), Fraction(100, 83))
        with self.assertRaises(ValueError):
            band(120, 100)

    def test_missing(self):
        self.assertEqual(classify(parse("NA|25|Y|N|text")), "wrong")
        self.assertEqual(classify(parse("28.0|NA|Y|Y|text")), "abstain")
        self.assertEqual(classify(parse("28|20|N|N|text")), "both")
        for line in [
            "",
            "28|20|N|N|",
            "28|20|no|N|test",
            "28|20|Y|N|why\nextra",
            "NaN|20|N|N|bad",
        ]:
            self.assertEqual(classify(parse(line)), "format")

    def test_abstract(self):
        with self.assertRaises(ValueError):
            abstract(b"<PubmedArticleSet/>")

    def test_rank(self):
        paras = ["kidney", "trial", "primary", "EMPA-KIDNEY", "renal", "efficacy"]
        self.assertEqual(
            list(panel(paras, [0, 2])),
            [(q, r[0], a, b) for q, r, a, b in rankings(paras, [0, 2])],
        )

    def test_pairs(self):
        design = {}
        for i in range(24):
            for arm, ids in [
                ("one", [1]),
                ("five", [1, 2, 3, 4, 5]),
                ("reverse", [5, 4, 3, 2, 1]),
                ("trial", [1, 2, 3, 4, 5]),
            ]:
                design[arm + str(i)] = {
                    "i": i,
                    "arm": arm,
                    "ids": ids,
                    "first": "18",
                    "five": "both",
                }
        output = dict.fromkeys(design, "28|20|Y|Y|evidence")
        output["reverse1"] = "28|25|Y|N|evidence"
        output["reverse0"] = "28|NA|Y|Y|evidence"
        report = compare(design, output)
        self.assertEqual(
            report["reversal"], {"answer": 2, "flags": 1, "incompatible_numbers": 1}
        )
        self.assertEqual(report["one"]["contexts"], 1)
        design["reverse1"]["ids"] = [1, 2, 3, 4, 5]
        with self.assertRaises(ValueError):
            compare(design, output)
        with self.assertRaises(ValueError):
            compare(design, {})


class TestIntersection(unittest.TestCase):
    def test_bounds(self):
        from evaluation.intersection import CONTROL, TREATED, gap

        self.assertEqual(gap(500), (-273, 153))
        for arm in (TREATED, CONTROL):
            for x in arm.bounds(500):
                e, n = arm.witness(500, x)
                self.assertEqual(e[0] + n[0], 500)
                for row, m in zip((e, n), (arm.events, arm.others)):
                    self.assertEqual(
                        (sum(row), row[0] + row[1], row[0] + row[2]),
                        (m.total, m.a, m.b),
                    )
        self.assertEqual(
            [i for i in range(3305) if (g := gap(i)) and g[0] < 0 < g[1]],
            list(range(66, 1052)),
        )

    def test_complete_small(self):
        from itertools import product

        from evaluation.intersection import Arm, Margin

        groups = {}
        for cells in product(range(4), repeat=4):
            if sum(cells) != 3:
                continue
            m = Margin(3, cells[0] + cells[1], cells[0] + cells[2])
            groups.setdefault(m, []).append(cells[0])
        for a, b in product(groups, repeat=2):
            for k in range(8):
                xs = [x for x in groups[a] if k - x in groups[b]]
                self.assertEqual(
                    Arm(a, b).bounds(k), (min(xs), max(xs)) if xs else None
                )

    def test_published_witnesses(self):
        from evaluation.intersection import CONTROL, TREATED

        for arm, events, denominators in [
            (TREATED, (109, 109, 138, 76), (500, 1025, 631, 1148)),
            (TREATED, (111, 107, 136, 78), (500, 1025, 631, 1148)),
            (CONTROL, (110, 196, 207, 45), (500, 1015, 651, 1139)),
        ]:
            row, others = arm.witness(500, events[0])
            self.assertEqual(row, events)
            self.assertEqual(tuple(a + b for a, b in zip(row, others)), denominators)

    def test_rounded_limits(self):
        self.assertEqual(
            counts(ROWS, Fraction(5, 4)),
            {
                "points": 11,
                "intervals": 2,
                "guaranteed": 2,
                "possible": 2,
                "upper_only": 4,
                "lower_only": 7,
            },
        )
        self.assertEqual(counts(ROWS, Fraction(6, 5))["possible"], 2)
