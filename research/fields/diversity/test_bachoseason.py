import os, unittest
from pathlib import Path
from bachoseason import read, plotted, months, tooth_means, I, J


class Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temps, cls.raw, cls.bones = read(Path(os.environ["BACHO_DIR"]))

    def test_temperature(self):
        p = plotted(self.temps)
        for layer in (I, J):
            match = [
                r
                for r in self.raw
                if r["Layer_unit"] == layer
                and r["averaging_method"] == "unmodelled_2point"
            ]
            r = p[layer, "mean annual"]
            self.assertEqual(len(match), int(r["N_data_points"]))
            self.assertEqual(len({t["Tooth"] for t in match}), int(r["N_teeth"]))
        self.assertEqual(p[I, "mean annual"]["pryor_T"], "-3.4")

    def test_equids(self):
        a, b = [tooth_means(self.raw, k) for k in (I, J)]
        self.assertEqual((len(a), len(b)), (3, 2))
        self.assertLess(max(a.values()), min(b.values()))

    def test_calendar(self):
        limits = [r[3] for r in self.bones if r[0] == "I" and r[4] > 0]
        self.assertEqual(len(limits), 9)
        for birth in range(1, 13):
            allowed = set.intersection(*(months(k, birth) for k in limits))
            self.assertEqual(len(allowed), 5)
            self.assertIn(birth, allowed)
