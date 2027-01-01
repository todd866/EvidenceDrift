import os
from pathlib import Path
import unittest
import bachosr as b

root = Path(os.environ["BACHO_DIR"])


class Audit(unittest.TestCase):
    def test_directions(self):
        p = b.strontium(root)
        self.assertEqual(
            [
                p[t]["winter"] - p[t]["summer"]
                for t in ("AA7-121", "AA7-52", "CC7-2813")
            ],
            [1839, 1857, -1269],
        )

    def test_groups(self):
        data = b.coverage(root, b.strontium(root))
        self.assertEqual(len(data), 5)
        self.assertEqual([k for k, v in data.items() if not v[1]], ["CC7-2605"])
        self.assertEqual(max(data, key=lambda k: data[k][3]), "CC7-2605")

    def test_replay(self):
        a, c, m = b.calibration(root)
        self.assertAlmostEqual((a[2] + c[2]) / 2, m[2])
        self.assertEqual([round(x[3], 1) for x in (a, c, m)], [13.2, 31.1, 22.3])
        self.assertEqual([a[-1], c[-1]], [["CC7-2478"], ["CC7-2605"]])
