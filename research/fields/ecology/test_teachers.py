import unittest
from teachers import F, exact, paths, overlap


class Checks(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(exact(3, 3, 0, 3), (F(1, 20), F(1, 10)))
        self.assertAlmostEqual(float(exact(12, 23, 1, 21)[0]), 0.0005690, places=7)
        self.assertEqual(exact(14, 30, 12, 27)[1], 1)

    def test_choice(self):
        self.assertEqual(
            [
                (i, j)
                for i in range(10)
                for j in range(11)
                if F(12 + i, 23) <= F(1 + j, 21)
            ],
            [(0, 10)],
        )

    def test_forward(self):
        for n in (15, 30, 60):
            stay, exit_count, enter = paths(n, 30, 14)
            self.assertEqual(stay + exit_count, n)
            self.assertEqual(stay + enter, 30)
            self.assertEqual(F(stay, n), F(14, 30) * F(30, n))

    def test_overlap(self):
        self.assertEqual(overlap(30, 12, 14), (0, 12))
        self.assertEqual(overlap(30, 18, 14), (2, 14))
