import unittest
from regimens import audit, frame, coding, components


class Regimens(unittest.TestCase):
    def test_identity(self):
        n=coding(frame(),'both')
        self.assertEqual(n[36,'IM'],n[37,'IM'])
        self.assertNotEqual(n[36,'VG'],n[44,'VG'])
        self.assertNotEqual(n[33,'VS'],n[37,'VS'])

    def test_isolates(self):
        g=components(range(4),[(1,2),(0,1)])
        self.assertEqual(g[2],g[0])
        self.assertNotEqual(g[0],g[3])

    def test_limits(self):
        broad=audit('label')
        narrow=audit('study')
        self.assertEqual(broad['supported'],broad['total'])
        self.assertEqual(narrow['supported'],narrow['direct'])
        self.assertEqual(narrow['robust'],0)
        self.assertEqual(narrow['groups'],5)
        self.assertEqual(broad['all_pairs'],15)
