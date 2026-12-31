import math
import unittest
import xml.etree.ElementTree as ET
from readmit import screen, additive


class Reconciliation(unittest.TestCase):
    def test_notes(self):
        xml = """<article><table-wrap><thead><tr><td>Overall N = 40<sup>1</sup></td>
            <td>N=20<xref>2</xref></td><td>n=20</td></tr></thead></table-wrap></article>"""
        self.assertEqual(list(screen(ET.fromstring(xml))),[(1,40,20,20,0)])

    def test_iqr(self):
        row = "<tr><td>Group</td><td>63 (72.7%)</td><td>13 (56.5%)</td><td>51 (78.5%)</td></tr>"
        iqr = "<tr><td>Days</td><td>20 (8–40)</td><td>18 (5–33)</td><td>20 (9–41)</td></tr>"
        xml = "<article><table-wrap><tbody>"+row.replace("63 (","64 (")*4+row+iqr+"</tbody></table-wrap></article>"
        self.assertEqual(list(additive(ET.fromstring(xml))),[(1,5,63,13,51,1)])

    def test_link(self):
        for p,rr in ((.05,3.407),(.2,2.781),(.4,2.111)):
            q = -math.expm1(3.641*math.log1p(-p))
            self.assertAlmostEqual(q/p,rr,places=3)
            self.assertAlmostEqual(math.log1p(-q)/math.log1p(-p),3.641)
        wald = (math.log(3.641)*3.92/math.log(5.935/2.234))**2
        self.assertLess(abs(wald-26.865),.02)
