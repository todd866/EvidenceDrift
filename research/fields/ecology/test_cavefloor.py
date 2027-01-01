import unittest
from cavefloor import bounds,pooled

class Pooling(unittest.TestCase):
    def test_constant(self):
        g=[dict(v=7,z=12),dict(v=200,z=12)]
        self.assertEqual(pooled(g,'z'),12)
        self.assertEqual(bounds(g,'z'),(11.5,12.5))

    def test_volume(self):
        g=[dict(v=1,z=1),dict(v=9,z=11)]
        self.assertEqual(pooled(g,'z'),10)
        self.assertEqual(bounds(g,'z'),(9,11))
        self.assertEqual(pooled(g*2,'z'),pooled(g,'z'))
