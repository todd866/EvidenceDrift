import unittest
from abcde import swaps, year_links, ET


class Trace(unittest.TestCase):
    def test_reciprocal(self):
        a=(1,'A',2020,2021)
        b=(2,'A',2021,2020)
        self.assertEqual(swaps([a,b,(3,'Z',2021,2020),(4,'A',2021,2022)]),[(1,2)])

    def test_wrong_anchor(self):
        with self.assertRaises(ValueError):
            year_links(ET.fromstring('<article><table-wrap><tr><td><xref rid="B">1</xref></td>'
                '</tr></table-wrap><ref-list><ref id="B"><label>2</label></ref></ref-list></article>'))
