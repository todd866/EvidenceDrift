import unittest
from fractions import Fraction as Q
from linked import EARLY, LATE, gap, select
from archshare import collisions, bounds


class Check(unittest.TestCase):
    def test_split(self):
        rows = [("M", "x", a, 11-a, 120) for a in (4, 4, 6)]
        self.assertEqual(collisions(rows), (3, 2, 2, 2))
        self.assertEqual(bounds(rows, 2), (Q(4), Q(5)))

    def test_link(self):
        rows = [dict(Tribe=k, Origin="CAST 101 Zhoukoudian", SOS=5, GLS=4, XFB=125)
                for k in EARLY + LATE if k != "Skhul V"]
        for s, label in [(8, "ORIGINAL"), (11, "TEST CAST")]:
            rows.append(dict(Tribe="Skhul V", Origin=label, SOS=s, GLS=4, XFB=125))
        for cast in (False, True):
            d = select(rows, cast)
            self.assertEqual(len(d), 7)
            self.assertEqual(gap(d, EARLY, LATE)[5], 16 if cast else 8)
        with self.assertRaises(AssertionError):
            select(rows + rows[:1], False)
        with self.assertRaises(AssertionError):
            select(rows[1:], True)
