import csv
from fractions import Fraction as F
from pathlib import Path
import unittest
from fertility_frame import pool
from selection_bounds import bounds,compatible


class Frame(unittest.TestCase):
    def test_published(self):
        with Path(__file__).with_name('fertility_frame.csv').open() as f:
            rows=list(csv.DictReader(f))
        self.assertEqual([round(float(rows[0][key]),2) for key in ['percent','lower','upper','I2']],
                         [16.98,11.62,22.33,99.41])
        self.assertEqual(len([r for r in rows if r['scenario'].startswith('omit_')]),10)

    def test_equal(self):
        a=dict(n=120,x=30)
        m,lo,hi,i,w=pool([a,a])
        self.assertAlmostEqual(m,30)
        self.assertEqual((i,w),(0,[50,50]))
        self.assertLess(lo,m)
        self.assertGreater(hi,m)
        with self.assertRaises(ValueError):
            pool([a])

    def test_selection(self):
        self.assertEqual(bounds(1,5,1),(F(1,5),F(1,5)))
        self.assertEqual(bounds(1,5,2),(F(1,9),F(1,3)))
        self.assertEqual(compatible(137,56),[])
        self.assertIn(267,compatible(4810,56))
        with self.assertRaises(ValueError):
            bounds(1,5,0)
