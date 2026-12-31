import unittest
from estuary import C1, merge, metrics, comparison, extreme, F


class Checks(unittest.TestCase):
    def test_pool(self):
        bos = merge(("BOS12", "BOS3"))
        self.assertEqual(bos[1:3], (136215, 473))
        self.assertLess(metrics(bos)[0], metrics(C1["SBLS"])[0])
        self.assertGreater(metrics(bos)[4], metrics(C1["SBLS"])[4])

    def test_totals(self):
        self.assertEqual(merge(C1), (673, 371505, 956, 5074, 5713))
        self.assertEqual(
            [k for k, (v, s, l, c, t) in C1.items() if l + c != t], ["BOS3"]
        )

    def test_density(self):
        self.assertAlmostEqual(float(metrics(C1["BOS3"])[2]), 2001 / 27.3)
        self.assertEqual(metrics(merge(["SMONE", "BOS12"]))[-1], F(298724, 44000))

    def test_worst_pair(self):
        self.assertEqual(extreme(), F(99994 * 317, 156 * 60000))

    def test_threshold(self):
        self.assertLess(comparison(243)[1], 1)
        self.assertGreater(comparison(244)[1], 1)
        self.assertEqual(comparison(comparison()[-1])[1], 1)
