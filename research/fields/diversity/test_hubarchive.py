import os
from pathlib import Path
import numpy as np
import unittest
from hubarchive import chronology, cohorts, tables

root = Path(os.environ["HUB_DIR"])


class Coverage(unittest.TestCase):
    def test_intervals(self):
        raw = chronology(root)
        self.assertEqual(len(raw), 12)
        self.assertEqual(raw["PA12"], (29104, 28678))
        v54, v62 = cohorts(root, raw)
        self.assertEqual([len(s[-1]) for s in (v54, v62)], [40, 57])
        self.assertEqual(v62[-1]["PA12"][2], 28891)
        self.assertTrue(v62[-1]["PA12"][-1])
        self.assertNotIn("I10899", v62[-1])

    def test_affinity(self):
        (x, m), (y, n) = tables(root)
        self.assertEqual(m[x.index("Vestonice16"), x.index("Kostenki14")], 10)
        self.assertEqual(np.nanmax(abs(n)), 2.6)
        self.assertEqual(np.isfinite(n).sum(), 30)
