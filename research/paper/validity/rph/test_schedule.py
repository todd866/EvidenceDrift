import unittest
from schedule import Schedule, classify, outcomes


class Schedules(unittest.TestCase):
    def test_axes(self):
        reference=Schedule(12,5)
        for months in (6,12):
            for visits in (2,5):
                self.assertEqual(classify(reference,Schedule(months,visits)),
                                 (months!=12,visits!=5))
        with self.assertRaises(ValueError):
            classify(reference,Schedule(0,2))

    def test_time_arm(self):
        rows=[['12 months'],['yes','11','12'],['24 months'],['yes','15 (50%)','8 (40%)']]
        self.assertEqual(outcomes(rows,'yes'),(8,15))
