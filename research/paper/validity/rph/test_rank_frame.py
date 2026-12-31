from fractions import Fraction as F
from itertools import permutations, product
from unittest import TestCase
from xml.etree import ElementTree as ET

from rank_frame import audit, first_only, interval, lower_size, screen


class Frame(TestCase):
    def test_necessary_on_mixtures(self):
        for n in (3,4):
            for a,b in product(permutations(range(n)), repeat=2):
                v = [F(2*x+y,3*(n-1)) for x,y in zip(a,b)]
                boxes = [(x,x) for x in v]
                self.assertEqual(audit(boxes)[0],"pass")
                self.assertEqual(lower_size(boxes),n)

    def test_failures(self):
        # Conserves total but cannot put two treatments first with certainty.
        self.assertEqual(audit([(F(x),F(x)) for x in (1,1,0,0)])[:2],("low",2))
        self.assertEqual(audit([interval(s,100) for s in ("76.3","70.1","3.6")])[0],"pass")
        self.assertEqual(lower_size([interval(s,100) for s in ("0.1","0.7","0.8")]),173)

    def test_layout(self):
        doc = ET.fromstring("""<table-wrap><table><thead><tr><th>T</th><th>SUCRA</th></tr>
        </thead><tbody><tr><td>a</td><td>0.6</td></tr><tr><td>b</td><td>0.4</td></tr>
        <tr><td>c</td><td>0.5</td></tr></tbody></table></table-wrap>""")
        outer = ET.Element("article")
        outer.append(doc)
        self.assertEqual(list(screen(outer))[0][-1][0],"pass")
        doc.find(".//td").set("rowspan","2")
        self.assertFalse(list(screen(outer)))

    def test_first_only(self):
        for mass in [[F(n,1000) for n in ns] for ns in
                     [(337,184,161,157,89,56,8,7,1),(514,177,120,97,68,17,7,0)]]:
            for j in range(len(mass)):
                v = first_only(mass,j)
                self.assertEqual(sum(v),F(len(v),2))
                self.assertGreater(v[j],max(v[:j]+v[j+1:]))
        for k in range(4):
            mass = [F(n,10) for n in [1,2,3,4]]
            result = [F(0)]*4
            for top,p in enumerate(mass):
                orders = [v for v in permutations(range(4)) if v[0]==top and
                          (top==k or v[1]==k)]
                for order in orders:
                    for j in range(4):
                        result[j] += p*F(3-order.index(j),3*len(orders))
            self.assertEqual(first_only(mass,k),result)
