import os
import unittest
import pymupdf
from facewaves import read,project,center,diff,compare


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.path = os.environ['FACE_PDF']
        cls.data = read(cls.path)

    def test_positions(self):
        # Independent ordering by page coordinates rather than PDF text flow.
        cells = {}
        with pymupdf.open(self.path) as doc:
            for j in range(6):
                words = doc[j+2].get_text('words')
                rows = []
                for x,y,_,_,v,*_ in words:
                    if x<85 and v.isdigit() and 4<=int(v)<=18:
                        row = sorted(w for w in words if abs(w[1]-y)<2)
                        if len(row)==12 and row[0][4]==v:
                            rows.append((y,int(v),row))
                self.assertEqual(len(rows),30)
                for k,(_,a,row) in enumerate(sorted(rows)):
                    for t in range(4):
                        cells[k//15,t,a,j] = float(row[1+2*t][4].replace(',','.'))
        self.assertEqual(len(cells),720)
        self.assertEqual(cells,self.data)

    def test_scale_invariance(self):
        changed = {k:v*(1.07 if k[1]==3 else 1) for k,v in self.data.items()}
        for s in (0,1):
            self.assertAlmostEqual(compare(self.data,s,3)[1][0],compare(changed,s,3)[1][0])

    def test_projection(self):
        self.assertEqual(project([-1,1],[2,-2]),(-.5,1.))
        self.assertAlmostEqual(project([1,1],[2,-2])[1],0)

    def test_period_difference(self):
        for s in (0,1):
            full = compare(self.data,s,3,ref=1)[1][0]
            reduced = compare(self.data,s,3,ref=1,keep=(0,1,2,3,5))[1][0]
            self.assertLess(full,-.49)
            self.assertLess(abs(reduced),.08)
