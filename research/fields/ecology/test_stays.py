import unittest
from stays import CI, DATA, F, fit, pool, rates


class Layers(unittest.TestCase):
    def test_totals(self):
        self.assertEqual(pool(DATA), (3404, 14484, 50, 79))
        self.assertEqual(pool(CI), (3050, 13411, 32, 69))

    def test_mixture(self):
        w, p = fit(*CI)
        self.assertTrue(0 < w < 1)
        self.assertEqual(p[0], 4481)
        # Independently solve the two equations in whole assemblage units
        det = 312 * 8445 - 1584 * 485
        a, b = F(1154 * 8445 - 4481 * 1584, det), F(312 * 4481 - 485 * 1154, det)
        self.assertEqual(p[1:], (8 * a + 12 * b, 5 * a + 34 * b))
        self.assertEqual(max(int(rates(DATA[k])[2] * 1154) for k in CI[:2]), 24)

    def test_robustness(self):
        for f, r in [(False, True), (False, False), (True, False)]:
            other = set(DATA) - set(CI) - {"CH/CI"}
            if r:
                other.add("CH/CI")
            for omit in ["none", *DATA]:
                group = set(CI) - {omit}
                if f and omit != "CH/CI":
                    group.add("CH/CI")
                l, s, c, t = pool(group)
                L, S, C, T = pool(other - {omit})
                self.assertGreater(s * L, S * l)
                self.assertLess(3 * c * L, C * l)
                self.assertLess(t * L, T * l)
