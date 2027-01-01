from unittest import TestCase
from vaultjoin import nearest

class Nearby(TestCase):
    def test_distance(self):
        d=[('7',12,'x'),('8',9,'y'),('8',20,'z')]
        self.assertEqual(nearest(d,'8',12),(3,'y'))
        self.assertEqual(nearest(d,'8',18),(2,'z'))
        self.assertEqual(nearest(d,'7',12),(0,'x'))
    def test_missing(self):
        self.assertEqual(nearest([],'6',10),(float('inf'),'-'))
    def test_enclosed(self):
        self.assertEqual(nearest([('6',133320335,'rs11759873')],'6',133334925),
                         (14590,'rs11759873'))
