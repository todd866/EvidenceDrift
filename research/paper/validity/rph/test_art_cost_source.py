import unittest
from art_cost_source import AGE, SOCIAL, weighted


class Source(unittest.TestCase):
    def test_means(self):
        self.assertEqual(sum(v for _,v in SOCIAL[1:]),382731)
        self.assertEqual(round(weighted(AGE)),144393)
        self.assertEqual(round(weighted(SOCIAL)),134083)
        self.assertEqual(round(weighted([(40,95590)]+SOCIAL[1:])),134092)

    def test_band_summary(self):
        self.assertEqual(weighted([(74,100000),(21,300000),(4,500000),(1,700000)]),164000)
