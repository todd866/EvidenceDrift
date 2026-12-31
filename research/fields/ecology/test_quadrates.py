import unittest
from quadrates import squares, density, layouts, F


class Checks(unittest.TestCase):
    def test_chart(self):
        from quadrates import plot_bounds

        self.assertEqual(plot_bounds(4), [(12, 12), (14, 15)])

    def test_bands(self):
        intervals = ((17, 47), (40, 76), (42, 90), (80, 200), (201, 252), (253, 785))
        observed = {
            "".join(
                label
                for label, (lo, hi) in zip("ADJSIT", intervals)
                if lo <= x / 2 <= hi
            )
            for x in range(1572)
        }
        self.assertEqual(
            observed, {"", "A", "AD", "ADJ", "DJ", "J", "JS", "S", "I", "T"}
        )

    def test_totals(self):
        rows = list(layouts())
        self.assertEqual(len(rows), 20)
        for r in rows:
            self.assertEqual(sum(r), 35)
            self.assertEqual(
                [sum(r[i:j]) for i, j in [(0, 3), (1, 4), (2, 6), (5, 7)]],
                [9, 7, 7, 14],
            )
        self.assertEqual({sum(r[:6]) for r in rows}, set(range(12, 17)))

    def test_missing(self):
        r = [x for u in range(36) for x in layouts(u)]
        self.assertEqual({sum(x[:6]) for x in r}, set(range(9, 17)))

    def test_volume(self):
        self.assertEqual(density(squares), F(65270, 326))
        self.assertEqual(density(squares, 9), F(65360, 326))
        self.assertEqual(sum(round(density([r]) * 10) for r in squares), 24038)
