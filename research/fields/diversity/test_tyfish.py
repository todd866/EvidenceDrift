import unittest
from tyfish import ROWS, check, screen, implied

class Ratios(unittest.TestCase):
    def test_quality(self):
        for name, row in ROWS.items():
            fish=name.startswith('fish')
            self.assertEqual(screen(fish,*row[3:5]),not fish)
            self.assertEqual(check(row)[2],name=='fish2')
            self.assertEqual(check(row,12.011)[2],not fish)
    def test_mass(self):
        for x,mass in [(26,12.011),(8.5,14.007)]:
            s=.18
            r=round((x/mass)/(s/32.06))
            lo,hi=implied(x,r,mass)
            self.assertTrue(lo<=s<=hi)
            self.assertGreater(lo,.135)
    def test_boundaries(self):
        self.assertTrue(screen(True,225,80))
        self.assertFalse(screen(True,226,80))
        self.assertTrue(screen(False,300,100))
