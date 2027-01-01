import os
import unittest
import xml.etree.ElementTree as ET
from decimal import Decimal as D
from pathlib import Path

from bitejoint import old, recent, threshold


class Joint(unittest.TestCase):
    def test_linear(self):
        a = (0, D(200), D(120), D(-3))
        b = (20, D(180), D(100), D(2))
        self.assertEqual(threshold(a, b), (D(12), D(".90"), D(".54")))

    def test_no_cut(self):
        a = (0, D(200), D(120), D(1))
        self.assertEqual(threshold(a, a), (0, 1, D(".60")))

    def test_extrapolation(self):
        a = (0, D(200), D(120), D(-3))
        b = (10, D(190), D(110), D(-1))
        self.assertEqual(threshold(a, b)[0], 15)

    @unittest.skipUnless("BITE_DATA" in os.environ, "use replay for tables")
    def test_rows(self):
        p = Path(os.environ["BITE_DATA"])
        before = old(ET.parse(p / "led"))
        after = recent(ET.parse(p / "article"))
        self.assertEqual(before["human", "MALP"][-1][-1], D("-0.99"))
        self.assertEqual(after["human", "MALP"][-1][-1], 1)
        self.assertEqual([x[0] for x in before["chimpanzee", "KSAN1"]], [0, 25, 30])
        self.assertEqual(after["chimpanzee", "Homo habilis"][-1][0], 45)
