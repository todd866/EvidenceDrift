from unittest import TestCase
from pathlib import Path
import numpy as np
from arches import allocation, outcome


class Arches(TestCase):
    def test_equal_volume(self):
        x = np.arange(-60, 61)
        ray = (x, np.where(x < 0, 23, 0), np.full_like(x, 19))
        for offset in (-2, 0, 2):
            a = allocation(ray, 28, 19, offset)
            np.testing.assert_allclose(a.sum(1), a[0].sum())
            self.assertAlmostEqual(a[-1, x < 0].sum(), a[-1, x > 0].sum())
            np.testing.assert_allclose(a[2], (a[0] + a[-1]) / 2)
            self.assertLessEqual(a.max(), 4)

    def test_eye_still_first(self):
        # Bone begins two units behind the eye, then one. Eye engages first in both.
        v = outcome(np.array([2.0]), np.array([[1.0]]), 100)[0]
        self.assertEqual(v[0, 1], 0)
        self.assertEqual(v[5, 1], 1)
        self.assertAlmostEqual(v[2, 1], (2 + np.sqrt(28) - 1 - np.sqrt(31)) / 2)

    def test_interception(self):
        v = outcome(np.array([1.0]), np.array([[4.0]]), 100)[0]
        self.assertTrue(v[1].all())
        np.testing.assert_array_equal(v[3], [1, 0, 0])

    def test_rounding_inputs(self):
        rows = [
            l.split()
            for l in Path(__file__).with_name("arches.txt").read_text().splitlines()
            if l.startswith("split CT1500 ") and "19 0 all" in l
        ]
        self.assertEqual(
            {r[2]: (r[6], r[-1]) for r in rows},
            {"vertical": ("0.4418", "0.7655"), "across": ("2.8867", "0.9589")},
        )
