from itertools import product
import unittest
from unittest.mock import patch
from browear import wins, bounds, grades, EAST, E_NAMES


class Checks(unittest.TestCase):
    def test_orders(self):
        for x in product((0,1), repeat=7):
            count = sum(i<j for i,v in enumerate(x) if v for j,w in enumerate(x) if not w)
            self.assertEqual(wins(x),count)

    def test_missing(self):
        self.assertEqual(bounds(92,154,695),(107,54,92))
        self.assertEqual(bounds(65,115,17),(2,1,17))
        self.assertEqual(bounds(5,8,500),(4,2,5))

    def test_side_boundaries(self):
        east = ("Liujiang 1 rt yes 1 CT lt yes 1 CT Minatogawa 1 rt yes 1 [4]; cast lt absent 0 "
                "Minatogawa 2 rt yes 2 Minatogawa 4 rt yes 1 [4] Wajak 1 rt absent 0 "
                "ZKD-UC 101 rt absent 0 cast lt absent 0 cast ZKD-UC 102 rt yes 1 cast ")
        with patch("browear.source",return_value=east),patch("browear.ORDER",tuple(E_NAMES)):
            self.assertEqual(grades(),{"Liujiang 1":(1,1),"Minatogawa 1":(1,0),
                                       "Minatogawa 4":(1,),"ZKD-UC 101":(0,0)})
