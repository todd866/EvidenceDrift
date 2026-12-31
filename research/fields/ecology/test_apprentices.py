from apprentices import matrix, weights, grid, step, run, dot
from statistics import mean
import unittest


class Checks(unittest.TestCase):
    def test_geography(self):
        from apprentices import alternative

        for gap in (0, 6):
            self.assertEqual(alternative(gap), matrix(5 + gap // 2))
            for i, o in [(1, 4), (1, 2), (2, 2), (3, 2)]:
                m = alternative(gap, i, o)
                self.assertEqual([sum(row) for row in m], [10] * 3)
                self.assertGreaterEqual(min(sum(m, ())), 0)
                self.assertEqual(m[0][0] - m[1][0], gap)
                self.assertEqual(m[2][0] + m[2][1] - m[0][2] - m[1][2], o - 2 * i)

    def test_grid(self):
        ms = list(grid())
        self.assertEqual(len(set(ms)), 21)
        for m in ms:
            self.assertEqual(list(map(sum, m)), [10] * 3)
            self.assertEqual(list(map(sum, zip(*m))), [12, 10, 8])
            w = weights(m)
            self.assertEqual([dot(w, c) for c in zip(*m)], [10 * x for x in w])
            self.assertAlmostEqual(mean(run([m], (0, 0, 0), start=0.37)), 0.37)

    def test_margins(self):
        for p in ((0.1, 0.4, 0.6), (0.5,) * 3):
            q = [step(p, m, (-0.02, 0.026, 0.004)) for m in grid()]
            for x in q:
                self.assertAlmostEqual(mean(x), mean(q[0]))

    def test_derivative(self):
        for seq in ([5], [8], [8, 5], [5, 8], [5] * 10 + [8] * 10):
            ms = list(map(matrix, seq))

            def avg(scale):
                p = run(ms, (-20 * scale, 26 * scale, 4 * scale))
                return dot(p, (0.4, 0.4, 0.2))

            h = 1e-8
            measured = (avg(h) - avg(-h)) / (2 * h * 0.25)
            total = gap = 0
            for i in range(200):
                total += (68 + 2 * gap) / 50
                gap = (seq[i % len(seq)] - 5) / 5 * (gap - 46)
            self.assertAlmostEqual(measured, total, places=4)

    def test_reversal(self):
        for start in (0.01, 0.5, 0.99):
            for a in (5, 8):
                final = mean(run([matrix(a)], (-0.02, 0.026, 0.004), start=start))
                self.assertEqual(final > start, a == 5)
