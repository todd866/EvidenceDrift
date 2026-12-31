from pathlib import Path
import unittest
import numpy as np
from tails import budgets, curve, LABELS

HERE = Path(__file__).parent


class Tails(unittest.TestCase):
    def test_budget(self):
        x, z = np.meshgrid(np.arange(-50, 51), np.arange(-30, 31))
        shifts, ratio = budgets((x.ravel(), np.zeros(x.size), z.ravel()), 28)
        self.assertAlmostEqual(ratio, 1)
        self.assertEqual(len(set(LABELS)), 16)
        np.testing.assert_allclose(shifts[1:].sum(1), shifts[-1].sum())
        self.assertTrue((shifts[0] == 0).all())
        pure = np.stack([shifts[LABELS.index(key)] for key in ("400", "040", "004")])
        for key, row in zip(LABELS, shifts):
            np.testing.assert_allclose(
                np.array(list(map(int, key))) @ pure / 4, row, atol=1e-12
            )

    def test_rerank(self):
        # The second path becomes worst after the edit.
        a = curve(np.array([[4, 1], [3, 3], [2, 2]]))
        np.testing.assert_array_equal(a[:, 0] - a[:, 1], [1, 2, 3])

    def test_previous_endpoints(self):
        before = {}
        for line in (HERE / "arches.txt").read_text().splitlines():
            p = line.split()
            if p[0] == "endpoints" and p[3:6] == ["19", "0", "4"]:
                before[p[1], 0 if p[2] == "across" else 90] = p[6:8]
        found = {}
        for line in (HERE / "tails.txt").read_text().splitlines():
            p = line.split()
            if p[1] == "fraction":
                name = p[0]
                self.assertEqual(float(p[-1]), 1.0)
            if p[0] in ("0", "90") and len(p) == 4:
                found[name, int(p[0])] = p[1:3]
        self.assertEqual(len(found), 8)
        self.assertEqual(found, before)
