from unittest import TestCase
import inland as m


class Contrast(TestCase):
    def test_totals(self):
        self.assertEqual(m.counts(m.ROWS), (1586, 11873, 15045, 9, 282, 288))
        for _, l, s, t, _, b, d in m.ROWS:
            self.assertEqual(t, 2 * l + s)
            self.assertGreater(b, 0)

    def test_certificate(self):
        x = sorted(3050 * r[2] - 13411 * r[1] for r in m.ROWS)
        y = sorted(32 * r[1] - 3050 * r[4] for r in m.ROWS)
        self.assertEqual(x[:2], [-157111, 357658])
        self.assertEqual(y[:7], [-4116, -682, 386, 704, 1504, 1664, 2400])
        self.assertLess(sum(y[:6]), 0)

    def test_subsets(self):
        base = m.stays.rates(m.stays.pool(m.stays.CI))
        self.assertEqual(base[:2], (m.F(13411, 3050), m.F(32, 3050)))
        for k in range(1, 13):

            def independent(row):
                return row[2] * 3050 - row[1] * 13411, 32 * row[1] - 3050 * row[4]

            for combo in m.combinations(m.ROWS, k):
                x, y = map(sum, zip(*map(independent, combo)))
                self.assertEqual(m.score(combo, base), (x > 0, y > 0))
