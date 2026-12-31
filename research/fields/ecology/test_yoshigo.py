from unittest import TestCase
from fractions import Fraction as F
from yoshigo import TOTAL, HIGH, LOW, centered, associations


class Yoshigo(TestCase):
    def test_summary(self):
        self.assertEqual((HIGH[0], LOW[0], HIGH[3], LOW[3]), (14, 24, 11, 14))
        self.assertEqual(round(TOTAL[1] / TOTAL[0] / 10, 1), -11.0)
        for s in (TOTAL, HIGH, LOW):
            n, e, ee, k, x, *_ = s
            self.assertLessEqual(e * e, ee * n)
            self.assertGreater(n, k)
            self.assertTrue(all(0 < r < 1 for r in associations(centered(s))))

    def test_decompose(self):
        for key, cross in [(5, 10), (6, 11)]:

            def avg(g, k):
                return F(g[k], g[3])

            def cov(g):
                return g[cross] - g[4] * avg(g, key)

            between = (
                F(11 * 14, 25)
                * (avg(HIGH, 4) - avg(LOW, 4))
                * (avg(HIGH, key) - avg(LOW, key))
            )
            self.assertEqual(cov(TOTAL), between + cov(HIGH) + cov(LOW))
            self.assertTrue(F(11, 100) < between / cov(TOTAL) < F(13, 100))

    def test_shift(self):
        n = TOTAL[3]
        # Adding a common later-life offset leaves every centered product unchanged.
        s = list(TOTAL)
        s[8] += 2 * 30 * s[5] + n * 30**2
        s[5] += n * 30
        s[10] += 30 * s[4]
        for a, b in zip(centered(s), centered(TOTAL)):
            self.assertAlmostEqual(a, b)
