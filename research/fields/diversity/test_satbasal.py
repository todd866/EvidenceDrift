from pathlib import Path
import os
import unittest
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from satbasal import data, compatible, limits, F


class Workbook(unittest.TestCase):
    def setUp(self):
        self.root=Path(os.environ['SAT_DATA'])
        self.rows=data(self.root)

    def test_cells(self):
        with ZipFile(self.root/'sat4.xlsx') as z:
            xml=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
        cells={c.attrib['r']:c for c in xml.findall('.//{*}c')}
        for i,name,f,s,v,n in self.rows:
            for col,num in zip('EFGH',[f,s,v,n]):
                cell=cells[col+str(i)]
                self.assertIsNone(cell.find('{*}f'))
                self.assertAlmostEqual(float(cell.findtext('{*}v')),float(num),places=12)

    def test_bounds(self):
        for row in self.rows:
            i,_,f,s,z,_=row
            self.assertEqual(compatible(row),i not in [12,27,28,29,30])
            eps=F(1,2000000)
            a,b=limits(abs(f),s)
            self.assertEqual(a,(abs(f)-eps)/(s+eps))
            self.assertEqual(b,(abs(f)+eps)/(s-eps))
            if i>=27:
                self.assertLess(b,2)
                self.assertGreater(abs(z),18)

    def test_screen(self):
        self.assertEqual([x[1] for x in self.rows if abs(x[2])>=3*x[3]],['Morocco-HG','Ust_Ishim'])
