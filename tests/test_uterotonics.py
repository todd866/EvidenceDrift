import unittest
from dataclasses import replace
from itertools import combinations, product

from evaluation.uterotonics import Row, pool, read, report, union_bounds


class Figures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = report()
        cls.plots = read()

    def test_printed_totals_before_removal(self):
        for f, n, k, e, lo, hi, q in [
            (3, 2497, 11, -111.07, -189.34, -32.80, 349.87),
            (4, 1646, 8, 0.37, 0.04, 0.71, 166.53),
            (5, 1787, 8, 0.52, 0.36, 0.77, 5.62),
            (6, 2663, 12, 0.17, 0.07, 0.37, 88.38),
            (7, 2439, 10, 0.27, 0.12, 0.57, 7.48),
            (8, 1311, 3, 0.67, 0.28, 1.60, 4.91),
            (9, 3652, 19, 0.58, 0.41, 0.82, 36.62),
        ]:
            r = self.audit["printed"][f]
            self.assertEqual((n, k), (r["entries"], r["rows"]))
            self.assertEqual(
                [round(r[key], 2) for key in ("point", "lower", "upper", "Q")],
                [e, lo, hi, q],
            )
        self.assertEqual(self.audit["printed"][7]["estimable"], 7)
        self.assertEqual(self.audit["printed"][8], self.audit["without19"][8])
        self.assertNotIn(20, {x.reference for x in self.plots[5]})
        self.assertEqual(
            {
                f
                for f, rows in self.plots.items()
                if any(x.reference == 19 for x in rows)
            },
            {3, 4, 5, 6, 7, 9},
        )

    def test_outcome_accounting(self):
        for k, est, lo, hi in [
            ("nausea", 0.59, 0.33, 1.05),
            ("headache", 0.53, 0.34, 0.84),
            ("pain", 0.69, 0.31, 1.56),
            ("fever", 0.69, 0.07, 6.34),
            ("hypotension", 1.57, 0.22, 11.22),
        ]:
            r = self.audit["symptoms"][k]
            self.assertEqual(
                [round(r[v], 2) for v in ("point", "lower", "upper")], [est, lo, hi]
            )
        cases = self.plots[9]
        self.assertEqual([sum(r.values[j] for r in cases) for j in (0, 1)], [194, 278])
        t = self.audit["union"]
        self.assertEqual(t["all"]["listed"]["arm_a"], [132, 194, 562])
        self.assertEqual(t["all"]["listed"]["arm_b"], [145, 275, 562])
        self.assertLess(t["all"]["common"]["rd"][1], 0)
        self.assertEqual(t["without19"]["common"]["rd"][1], 0)
        self.assertGreater(t["without19and20"]["common"]["rd"][1], 0)
        with self.assertRaises(ValueError):
            union_bounds(cases + [cases[0]])
        with self.assertRaises(ValueError):
            union_bounds([replace(cases[0], n_a=61)] + cases[1:])
        with self.assertRaises(ValueError):
            pool(cases + self.plots[5])

    def test_sharp_by_enumeration(self):
        # Exhaust all arrangements of three outcomes on three people.
        n = 3
        for sizes in product(range(n + 1), repeat=3):
            options = [list(combinations(range(n), k)) for k in sizes]
            unions = {len(set().union(*z)) for z in product(*options)}
            rows = [Row(9, str(i), 19, n, n, (k, k)) for i, k in enumerate(sizes)]
            self.assertEqual(union_bounds(rows)["arm_a"], [min(unions), max(unions), n])

    def test_haemoglobin_policy_choices(self):
        r = self.audit["haemoglobin"]
        self.assertAlmostEqual(r["n130_printed"]["without19"]["p"], 0.07774, places=5)
        self.assertEqual(r["n60_printed"]["all"]["entries"], 1576)
        self.assertEqual(r["n60_aligned"]["without19"]["entries"], 1396)
        self.assertEqual(
            sum(v["lower"] <= 0 for v in self.audit["haemoglobin_omit_one"].values()), 5
        )
        a = r["n130_aligned"]["all"]
        self.assertEqual(
            [round(a[k], 2) for k in ("point", "lower", "upper")], [0.46, 0.14, 0.79]
        )
        self.assertGreater(a["p"], 0.001)
        for n in (60, 130):
            self.assertLess(r[f"n{n}_printed"]["without19"]["lower"], 0)
            self.assertGreater(r[f"n{n}_aligned"]["without19"]["lower"], 0)
