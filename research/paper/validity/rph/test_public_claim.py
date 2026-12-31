import unittest
from public_claim import classify, wald, check


class MarginAudit(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(classify(-77,43,50),dict(clear_margin=False,
            includes_zero=True,entirely_below_margin=False))
        self.assertFalse(classify(-50,20,50)['clear_margin'])
        self.assertTrue(classify(-49,20,50)['clear_margin'])
        self.assertTrue(classify(-80,-51,50)['entirely_below_margin'])

    def test_refusals(self):
        with self.assertRaises(ValueError):
            classify(5,-1,2)
        with self.assertRaises(ValueError):
            check('','','')

    def test_published_rounding(self):
        self.assertEqual([round(v,1) for v in wald(248,257,533)],[-1.7,-7.7,4.3])
