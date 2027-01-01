import unittest
from skullheel import D,align,sign


class Orientation(unittest.TestCase):
    def test_reverse(self):
        self.assertEqual(align('G','A','G',D('.65'),D('-.036')),(D('.35'),D('.036')))

    def test_keep(self):
        self.assertEqual(align('A','A','G',D('.65'),D('-.036')),(D('.65'),D('-.036')))

    def test_mismatch(self):
        for other in ['G','A']:
            with self.assertRaises(ValueError):
                align('T','A',other,D('.65'),D('-.036'))

    def test_zero_and_small_p(self):
        self.assertEqual(sign(D('-0.000')),0)
        self.assertGreater(D('7e-328'),0)
