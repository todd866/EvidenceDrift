import os
from unittest import TestCase
import xml.etree.ElementTree as ET
from transect import distances, chart, Path, LAT, LON, np, R
from shelfarea import grid, ocean


class TestShelf(TestCase):
    def test_ranges(self):
        path = Path(os.environ["CAPE_DATA"])
        for factor in [1, 2]:
            a = distances(path, factor, range(40, 81))
            self.assertEqual(list(a.values()), sorted(a.values()))
            self.assertTrue(a[66] < 10 < a[67])
            self.assertTrue(a[60] < 5 and a[72] > 14)
            ET.fromstring(chart(a, a))

    def test_independent(self):
        # Unit-vector chord distances on the sphere.
        path = Path(os.environ["CAPE_DATA"])
        z, _, _ = grid(path)

        def xyz(lat, lon):
            a, b = np.deg2rad([lat, lon])
            return np.array([np.cos(a) * np.cos(b), np.cos(a) * np.sin(b), np.sin(a)])

        for h, d in distances(path, 1, [50, 60, 72]).items():
            i, j = np.where(ocean(z, -h))
            points = xyz(32.5 + (i + 0.5) / 240, 19.5 + (j + 0.5) / 240)
            chord = np.linalg.norm(points - xyz(LAT, LON)[:, None], axis=0).min()
            self.assertAlmostEqual(2 * R * np.arcsin(chord / 2), d, places=7)
