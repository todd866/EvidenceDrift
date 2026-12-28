"""Independent checks of plot reconstruction and cross-review report matching."""

import unittest
from itertools import product

from evaluation.pcos_homa import RETRACTED, dl, report, rounding, selected
from evaluation.uterotonic_sources import classify, normalize, sections


class Sensitivity(unittest.TestCase):
    def test_reproduce_before_removing_both_strata(self):
        r = report()
        self.assertEqual(len(selected()), 14)
        self.assertEqual(len(selected(RETRACTED)), 12)
        self.assertAlmostEqual(sum(selected()[i - 1][3] for i in RETRACTED), 14.36)
        for name, targets in [
            ("plotted", (0.961, 0.156, 1.765, 0.019)),
            ("without67", (0.693, -0.144, 1.531, 0.105)),
        ]:
            for key, target in zip(
                ("point", "lower", "upper", "p"), targets, strict=True
            ):
                self.assertAlmostEqual(r[name][key], target, delta=0.001)
        for row, w in zip(selected(), r["plotted"]["weights"], strict=True):
            self.assertAlmostEqual(row[-1], w, delta=0.0051)
        self.assertAlmostEqual(
            r["without67"]["printed_weights_point"], 0.704, delta=0.001
        )
        self.assertEqual(
            sum(lim < 0 for lim in r["single_row_lower_limits"].values()), 3
        )
        self.assertGreater(r["plotted_rounding"]["lower"][0], 0.13)
        self.assertLess(r["without67_rounding"]["lower"][1], -0.12)

    def test_enclosure_contains_all_rounding_corners_of_small_examples(self):
        for pts in [(-2, 1), (0.2, 0.2), (-1, -3)]:
            rows = [(y, y - 0.7, y + 0.7, 50) for y in pts]
            bounds = rounding(rows)
            for offsets in product((-0.0005, 0.0005), repeat=6):
                perturbed = [
                    (*(x + offsets[3 * i + j] for j, x in enumerate(r[:3])), r[-1])
                    for i, r in enumerate(rows)
                ]
                result = dl(perturbed)
                for key, (lo, hi) in bounds.items():
                    self.assertLessEqual(lo - 1e-12, result[key])
                    self.assertLessEqual(result[key], hi + 1e-12)
        with self.assertRaises(ValueError):
            dl(selected()[:1])
        with self.assertRaises(ValueError):
            rounding([(0, -0.0001, 0.0001, 50)] * 2)


class Crosswalk(unittest.TestCase):
    def test_whole_titles_and_duplicate_labels(self):
        t = normalize("A versus B in Caesarean haemorrhage [Polish]")
        short = "A vs. B in cesarean hemorrhage"

        def groups(*titles):
            return sections(
                "".join(
                    f"<h3>Trial {i} {{published}}</h3><span>{s}</span>"
                    for i, s in enumerate(titles)
                )
            )

        hits = classify(
            {18: t, 28: "other"},
            {
                "included": groups(short + " in a new setting"),
                "excluded": groups(short, short),
            },
        )
        self.assertEqual(hits, {18: ("excluded", 2), 28: ("unmatched", 0)})
        with self.assertRaisesRegex(ValueError, "conflicting"):
            classify({1: t}, {"included": groups(short), "excluded": groups(short)})
        with self.assertRaises(ValueError):
            list(sections("<html>missing</html>"))
