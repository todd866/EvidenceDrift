from shellmounds import add, label
import unittest

class Contrasts(unittest.TestCase):
    def test_reverse(self):
        d={}
        add(d,'M','G',-.001289,-.932,36450)
        add(d,'G','M',.001289,.932,36450)
        self.assertEqual(d,{'GM':(1289,932,36450)})
        with self.assertRaises(AssertionError):
            add(d,'G','M',.001289,.932,36451)

    def test_ids(self):
        self.assertEqual(label('JabuticabeiraII_111/112_~2200BP'),'M')
        self.assertEqual(label('GalhetaIV 1200BP'),'G')
        self.assertIsNone(label('Kaingang burial 100BP'))
