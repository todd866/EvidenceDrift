"""Mechanics checks on analytic solutions, symmetries and sampling."""

import math
import unittest

import numpy as np
from scipy.integrate import solve_ivp

from jaw import Shape, assembly, element, half_sine, mass_matrix, pulse, solve
from voxel import CORNERS, brick, material, rigid, strain


class Verification(unittest.TestCase):
    def test_cantilever(self):
        length = 50
        _, k, area, inertia = element(np.array([length, 0.0, 0.0]), 5.0)
        compliance = np.linalg.inv(k[6:, 6:])
        self.assertAlmostEqual(compliance[0, 0], length / (14000 * area))
        self.assertAlmostEqual(compliance[1, 1], length**3 / (3 * 14000 * inertia))
        self.assertAlmostEqual(compliance[2, 2], compliance[1, 1])
        self.assertAlmostEqual(compliance[3, 3], 1.3 * length / (14000 * inertia))

    def test_dynamic(self):
        duration = 0.005
        t = np.linspace(0, 3 * duration, 501)
        for w in [300, math.pi / duration, 3000]:

            def derivative(time, x, w=w):
                return x[1], (
                    math.sin(time * math.pi / duration) if time < duration else 0
                ) - w * w * x[0]

            direct = solve_ivp(
                derivative, [0, t[-1]], [0, 0], t_eval=t, rtol=1e-10, atol=1e-15
            )
            np.testing.assert_allclose(
                half_sine(w, t, duration), direct.y[0], atol=1e-13
            )

    def test_budget_and_mass(self):
        target = assembly(Shape(), False, "fixed")[-1]
        for budget in (True, "spare_neck"):
            shape = Shape(110, 9, 1.2)
            k, free, elements, volume = assembly(shape, budget, "spring")
            self.assertAlmostEqual(target, volume)
            np.testing.assert_allclose(k, k.T, atol=1e-8)
            m = mass_matrix(shape, elements)
            self.assertAlmostEqual(np.sum(m[::6, ::6]), volume * 1.8e-9, places=12)
            self.assertGreater(np.linalg.eigvalsh(k[np.ix_(free, free)]).min(), 0)

    def test_symmetry(self):
        for case in ("front", "up", "down", "molar", "premolar"):
            a, e, _ = solve(Shape(), case)
            self.assertGreater(e, 0)
            np.testing.assert_allclose(a, a[::-1], rtol=1e-8)
        for case in ("molar", "premolar", "front"):
            np.testing.assert_array_equal(
                solve(Shape(projection=3), case)[0], solve(Shape(projection=9), case)[0]
            )

    def test_sampling(self):
        for case in ("up", "side", "down", "front"):
            for ms in (0.002, 0.01):
                args = Shape(110, 9, 1.2), case, "spare_neck", "spring", ms
                np.testing.assert_allclose(
                    pulse(*args), pulse(*args, samples=4801), rtol=0.005
                )

    def test_voxel_patch(self):
        spacing = np.array([0.9, 1 / 0.9, 1.0])
        k = brick(spacing)
        x = CORNERS * spacing
        np.testing.assert_allclose(k @ rigid(x), 0, atol=1e-12)
        self.assertEqual(sum(np.linalg.eigvalsh(k) > 1e-9), 18)
        # Affine uniaxial extension with the two Poisson contractions.
        u = (x * [1, -0.3, -0.3]).ravel()
        np.testing.assert_allclose(
            material() @ strain(np.zeros(3), spacing) @ u,
            [1, 0, 0, 0, 0, 0],
            atol=1e-12,
        )
        self.assertAlmostEqual(u @ k @ u, np.prod(spacing))


if __name__ == "__main__":
    unittest.main()
