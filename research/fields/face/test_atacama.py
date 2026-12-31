import os
import unittest
from fractions import Fraction as F

import atacama as a


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = a.read(os.environ["ARICA_BOOK"])

    def test_totals(self):
        for p, expected in enumerate(
            [(97, 23, 22, 3), (78, 15, 10, 6), (70, 10, 5, 5)]
        ):
            group = [z for z in self.rows if z.period == p]
            skulls = [z for z in group if z.kind in ("Complete", "Cranium")]
            self.assertEqual(
                (
                    len(skulls),
                    sum(z.cranial for z in skulls),
                    sum(z.healed for z in skulls),
                    sum(z.acute for z in group),
                ),
                expected,
            )

    def test_interaction(self):
        from scipy.stats import hypergeom

        for field, total1, total2, males, observed in [
            ("healed", 22, 5, 19, 16),
            ("cranial", 23, 10, 23, 17),
        ]:
            weights = [
                hypergeom.pmf(i, 97, 52, total1)
                * hypergeom.pmf(males - i, 70, 43, total2)
                for i in range(total1 + 1)
            ]
            p = sum(v for v in weights if v <= weights[observed]) / sum(weights)
            self.assertAlmostEqual(float(a.interaction(self.rows, field)), p)

    def test_sites(self):
        x, y = [a.visible(a.sample(self.rows, p)) for p in (0, 2)]
        self.assertFalse({z.site for z in x} & {z.site for z in y})
        self.assertEqual(
            {z.site for z in y}, {"Playa Miller-3", "Playa Miller-4", "Playa Miller-9"}
        )
        local = [z for z in x if z.site == "Playa Miller-8"]
        self.assertEqual((len(local), sum(z.healed for z in local)), (13, 1))
        self.assertEqual((22 - 13 * a.rate(y, "healed")) / 84, F(295, 1176))
        for p, want in [(0, (73, 16)), (2, (43, 6))]:
            g = a.sample(self.rows, p, "M")
            self.assertEqual(
                (len(g), sum(z.healed if p == 0 else z.cranial for z in g)), want
            )

    def test_standardization(self):
        x, y = [a.visible(a.sample(self.rows, p)) for p in (0, 2)]
        u, v = a.standard(x, y)
        self.assertEqual(a.standard(y, x), [v, u])
        self.assertEqual([round(float(i), 4) for i in [u, v]], [0.2308, 0.0672])
