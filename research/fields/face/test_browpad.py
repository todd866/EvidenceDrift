from pathlib import Path
from unittest import TestCase
import numpy as np
from browpad import smooth, SPACING


class Contact(TestCase):
    def test_filter(self):
        n = np.indices((19, 1, 11)).reshape(3, -1).T
        p = n*SPACING
        p[104, 1] = 1
        system = n, p, object(), object(), object(), object(), np.ones(len(p), bool)
        q = smooth(system, 2)
        for i in (0, 2, 3, 4, 5, 6):
            self.assertIs(system[i], q[i])
        grid = q[1][:, 1].reshape(19, 11)
        self.assertAlmostEqual(grid.sum(), 1)
        self.assertAlmostEqual(grid[11, 5]/grid[9, 5], np.exp(-.5))
        self.assertAlmostEqual(grid[9, 6], grid[11, 5])
        self.assertEqual(p[104, 1], 1)
        np.testing.assert_array_equal(smooth(system, 0)[1], p)

    def test_report(self):
        def read(name):
            lines = Path(__file__).with_name(name+'.txt').read_text().splitlines()[1:]
            return {(int(a), int(b), w, float(h)): np.array(list(map(float, d)))
                    for a, b, w, h, *d in map(str.split, lines)}
        old = read('browproject')
        rows = read('browpad')
        self.assertEqual(len(rows), 36)
        for (a, b, w, h), d in rows.items():
            if w == '0' and (a, b, 'flat', h) in old:
                np.testing.assert_array_equal(d, old[a, b, 'flat', h])
            self.assertEqual(d[3], 0)
            self.assertLess(d[4], .000025)
            np.testing.assert_allclose(d[5:], rows[a, b, w, .1][5:], rtol=.001, atol=0)
        for width in ('0', '1', '2'):
            for site in (26, 51, 38):
                base, shifted = [rows[a, site, width, .05] for a in (0, 3)]
                self.assertLess(shifted[1], base[1])
                if site == 38:
                    self.assertEqual(shifted[7] < base[7], width == '0')
                else:
                    self.assertGreater(shifted[9], base[9])
