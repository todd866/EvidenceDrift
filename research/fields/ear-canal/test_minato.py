from fractions import Fraction as Q
import unittest
from minato import DATA, ratio, weighted_factor


class Sections(unittest.TestCase):
    def test_scale(self):
        for k in (2,3,7):
            a,j,q = ratio((3*k*k,7*k**4),(3,7))
            self.assertEqual((a,j,q),(k*k,k**4,1))

    def test_weights(self):
        # Three areas with mean 4 and sample SD 2.
        areas = (2,4,6)
        moments = (1,9,20)
        weighted = sum(moments)/Q(sum(a*a for a in areas))
        self.assertEqual(Q(10,16)/weighted_factor(3,4,2),weighted)

    def test_printed_components(self):
        # Independent check using the two perpendicular moments in Table 1.
        for bone,pairs in {
            "femur":[(19120,18920),(9050,11570),(14280,12040),(8370,10560),(20440,19090),(13720,13040)],
            "tibia":[(16880,7780),None,(13580,4720),(8510,4240),(21040,9820),(10220,5350)],
            "fibula":[(961,423),None,(1123,380),(439,239),(1444,703),(920,416)]
        }.items():
            for value,pair in zip(DATA[bone],pairs,strict=True):
                if pair is None:
                    self.assertIsNone(value)
                else:
                    self.assertLessEqual(abs(sum(pair)-value[1]),1 if bone=="fibula" else 10)
