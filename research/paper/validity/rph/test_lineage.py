import unittest
from xml.etree import ElementTree as ET
from lineage import linked,compare


class TestLineage(unittest.TestCase):
    def test_edge(self):
        d = ET.fromstring("""<article><body><p>wrong<xref ref-type="fig" rid="r"/></p>
        <p>right<xref ref-type="bibr" rid="a r"/></p></body>
        <back><ref id="r">1234</ref></back></article>""")
        self.assertEqual(linked(d,'1234'),['right'])
        self.assertEqual(linked(d,'4321'),[])

    def test_change(self):
        a = ('same','RPL','counsel',2)
        self.assertEqual(compare(a,('same','RPL','counsel',3)),(False,1))
        self.assertEqual(compare(a,('same','RPL','operate',2)),(True,0))
        with self.assertRaises(ValueError):
            compare(a,('same','infertility','operate',3))
