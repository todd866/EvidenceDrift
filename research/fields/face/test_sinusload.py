import os
import unittest
from fractions import Fraction as F
from itertools import product
import sinusload as s


class Peaks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if "SINUS_XML" not in os.environ:
            raise unittest.SkipTest("use replay_sinusload.sh to supply pinned XML")
        cls.data = s.read(os.environ["SINUS_XML"])

    def test_summary(self):
        self.assertEqual(
            s.balance(self.data, "printed"), [(-F(27, 100),) * 2, (0, 0), (0, 0)]
        )
        self.assertEqual(s.cutoff(s.changes(self.data, 0)), F(10, 29))
        self.assertEqual(s.cutoff(s.changes(self.data, 1)), F(3, 43))

    def test_endpoints(self):
        for mode, metric, i in product(
            ["two", "literal"], ["relative", "raw", "squared"], [0, 1]
        ):
            bounds = s.changes(self.data, i, metric, mode)
            p = s.cutoff(bounds)
            for j, site in enumerate(s.SITES):
                intervals = [
                    s.interval(self.data["strain", site, m][i], mode)
                    for m in ("MWOS", "MWS")
                ]
                vals = [s.diff(x, y, metric) for x, y in product(*intervals)]
                self.assertEqual(bounds[j], (min(vals), max(vals)))
            self.assertEqual(
                max(p * bounds[0][1] + (1 - p) * v for _, v in bounds[1:]), 0
            )

    def test_nearby(self):
        for i in [0, 1]:
            _, (c, _), (m, _) = s.changes(self.data, i)
            self.assertEqual(50 * c + 3 * m, 0)
            for sign in (-1, 1):
                y = self.data["strain", "Zygoma", "MWS"][i]
                lo, hi = s.interval(y, "literal")
                self.assertTrue(lo < F(y) + sign * F(1, 10000) < hi)
                self.assertEqual(
                    50 * (c + sign * F(1, 10000)) + 3 * m, sign * F(1, 200)
                )
