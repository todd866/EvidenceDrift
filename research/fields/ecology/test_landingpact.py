import unittest
from fractions import Fraction as F
import landingpact as l


class Pact(unittest.TestCase):
    def test_deviations(self):
        for r, expected in [(6, F(6, 5)), (2, F(18, 5)), (-1, F(6, 5))]:
            ok, attack, values, need = l.pact(r)
            self.assertEqual(values, [expected] * 2)
            self.assertEqual(ok, r == 2)
            self.assertEqual(attack, r > 0)
            self.assertEqual(need, 2)
        self.assertTrue(l.pact(-1, credit=1)[0])
        self.assertFalse(l.pact(-1, owner=F(4, 5), credit=1)[0])

    def test_threshold(self):
        for m in range(41):
            self.assertEqual(l.history(2, m, False, 0.05, years=1)[0], m <= 30)
            self.assertTrue(l.history(2, m, True, 0.05, years=1)[0])

    def test_symmetry(self):
        for m in range(41):
            _, _, a, b, p, _ = l.history(2, m, True, 0.05, wet=0)
            self.assertAlmostEqual(a + b, 1, places=11)
            self.assertAlmostEqual(p, 0.5, places=11)

    def test_recovery(self):
        _, _, a, b, p, recovered = l.history(2, 1, False, 0.05)
        self.assertLess(p, 0.5)
        self.assertGreater(recovered, 0.5)
        self.assertAlmostEqual(recovered, (0.05 * a + b) / 1.05)
        self.assertEqual(
            l.history(2, 31, True, 0.05)[1:], l.history(-1, 31, False, 0.05)[1:]
        )
