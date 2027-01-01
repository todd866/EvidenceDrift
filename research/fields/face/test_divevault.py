from pathlib import Path
from unittest import TestCase
from divevault import LOCI, GROUPS


class Evidence(TestCase):
    def setUp(self):
        lines = Path(__file__).with_name('divevault.txt').read_text().splitlines()
        self.ps = lines[1:8]
        self.heel = [r.split() for r in lines[9:58]]
        self.first = lines[59:]

    def test_segments(self):
        self.assertEqual({line.split()[0] for line in self.ps},set(LOCI))
        for row in self.ps:
            fields = row.split()
            p = list(map(float,fields[1:-1]))
            self.assertEqual(len(p),15)
            self.assertEqual(p.index(min(p))+1,int(fields[-1]))
            self.assertGreater(min(p),.05/105)
            self.assertGreater(min(p[i-1] for i in [5,10,11,12]),.05)

    def test_heel(self):
        self.assertEqual({(v[0],v[3]) for v in self.heel},{(rs,g) for rs in LOCI for g in GROUPS})
        for row in self.heel:
            self.assertEqual(row[2],LOCI[row[0]][2][0])
            b,se,l,h,p = map(float,row[5:10])
            self.assertAlmostEqual(l,b-se*1.96,5)
            self.assertAlmostEqual(h,b+se*1.96,5)
            if row[3]=='meta_hq':
                self.assertGreater(p,.05/7)

    def test_second_release(self):
        self.assertEqual(len(self.first),7)
        self.assertEqual(sum(r.endswith('absent') for r in self.first),2)
        self.assertTrue(all(float(r.split()[1])>.05 for r in self.first if not r.endswith('absent')))

    def test_published_minima(self):
        rows = [s.split('|') for s in Path(__file__).with_name('DIVEVAULT.md').read_text().splitlines() if s.startswith('| rs')]
        self.assertEqual(len(rows),7)
        for row,line in zip(rows,self.ps):
            v = line.split()
            self.assertEqual(row[1].split()[0],v[0])
            self.assertAlmostEqual(float(row[2]),min(float(v[j]) for j in (5,10,11,12)),3)
            self.assertAlmostEqual(float(row[3].split()[0]),min(map(float,v[1:-1])),3)
