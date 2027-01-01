import unittest
import numpy as np
from scipy.sparse import csr_matrix
from browframe import factor, changed, loads


class Frame(unittest.TestCase):
    def test_direct(self):
        rng = np.random.default_rng(2027)
        a, b = rng.normal(size=(2, 40, 40))
        k = csr_matrix(a.T @ a + b.T @ b + np.eye(40))
        extra = csr_matrix(b.T @ b)
        f = rng.normal(size=(40, 3))
        solve = factor(k)
        u = solve(f)
        np.testing.assert_allclose(k @ u, f, atol=1e-12)
        v = np.linalg.solve((k + 0.2 * extra).toarray(), f)
        expected = 1 - (v * f).sum(0) / (u * f).sum(0)
        np.testing.assert_allclose(
            changed(solve, k, extra, u, f), expected, atol=1e-10, rtol=0
        )
        np.testing.assert_allclose(
            changed(solve, k, k, u, f), 1 / 6, atol=1e-10, rtol=0
        )

    def test_contact(self):
        nodes = np.array(
            [(x, y, z) for x in range(78) for y in (3, 1) for z in range(9)]
        )
        f = loads(nodes)
        np.testing.assert_allclose(f.sum(0), 1)
        self.assertTrue(np.all(f[1::3][nodes[:, 1] == 3] == 0))
        self.assertTrue(np.all(np.count_nonzero(f, axis=0) == 45))

    def test_reference(self):
        from pathlib import Path

        base = Path("browenergy.txt").read_text().splitlines()
        here = Path("browframe.txt").read_text().splitlines()
        for start, r, mode in ((0, 0, "transfer"), (28, 0, "refit")):
            pos = here.index(
                f"added slices each side, held, bricks {r} {mode == 'refit'} 4483"
            )
            for label, offset in [
                ("forward", 3),
                (mode + " centre", 8),
                (mode + " mix", 12),
            ]:
                old = [float(x) for x in base[start + offset].split()[2:5]]
                new = next(line for line in here[pos:] if line.startswith(label + " %"))
                np.testing.assert_allclose(
                    [float(x) for x in new.split("% ")[1].split()],
                    old,
                    rtol=0,
                    atol=0.000551,
                )

    def test_outcome_summary(self):
        from pathlib import Path

        lines = Path("browframe.txt").read_text().splitlines()
        count = 0
        for i, line in enumerate(lines):
            if line.startswith("crossover"):
                centre, mix = [
                    np.array(row.split()[-3:], float) for row in lines[i - 2 : i]
                ]
                side = (mix - centre)[[0, 2]].mean()
                gain = centre[1] - mix[1]
                self.assertGreater(min(side, gain), 0)
                cross, diff = map(float, line.split()[-2:])
                self.assertAlmostEqual(cross, 100 * side / (side + gain), delta=0.01)
                self.assertAlmostEqual(
                    diff, (centre - mix) @ [0.2, 0.6, 0.2], delta=0.00016
                )
                self.assertEqual(diff > 0, cross < 60)
                count += 1
        self.assertEqual(count, 15)
