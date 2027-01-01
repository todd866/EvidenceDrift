from pathlib import Path
import unittest
from vaultbridge import ld


class Bridge(unittest.TestCase):
    def test_calls(self):
        self.assertIsNone(ld(b'0000',b'1100'))
        self.assertEqual(ld(b'1100',b'0101'),0)
        self.assertEqual(ld(b'1100',b'0011'),1)
        self.assertAlmostEqual(ld(b'1100',b'1000'),1/3)

    def test_scans(self):
        lines=Path(__file__).with_name('vaultbridge.txt').read_text().splitlines()
        scores={}
        for line in lines[1:]:
            if line.startswith("window_bp"):
                break
            name,best,*p=line.split()
            p=list(map(float,p))
            self.assertEqual(len(p),15)
            self.assertEqual(int(best),p.index(min(p))+1)
            scores[name]=p
        self.assertEqual(len(scores),15)
        self.assertLess(scores['rs2417867'][4],5e-8)
        self.assertGreater(min(scores['rs72753905']),.05)

    def test_heel(self):
        lines=Path(__file__).with_name('vaultbridge.txt').read_text().split('heel ID P.NI P.I INFO N\n')[1]
        rows={line.split()[0]:line.split()[1:] for line in lines.splitlines()}
        for name in ('rs2417867','rs10120728'):
            self.assertLess(max(map(float,rows[name][:2])),5e-8)
        self.assertGreater(min(map(float,rows['rs72753905'][:2])),.01)

    def test_overlap(self):
        text=Path(__file__).with_name('vaultbridge.txt').read_text()
        scans,rest=text.split('window_bp')
        peaks={s.split()[0]:int(s.split()[1]) for s in scans.splitlines()[1:]}
        middle,heel=rest.split('heel ID P.NI P.I INFO N\n')
        rows={line.split()[0]:line.split()[1:] for line in heel.splitlines()}
        hits=set()
        for line in middle.splitlines():
            if ' 111 ' in line:
                before=line.split(' 111 ')[0].split()
                if max(map(float,before[-3:]))<.05:
                    hits.add(before[1])
        self.assertEqual(len(hits),10)
        self.assertEqual(hits-peaks.keys(),{'rs10843092'})
        frontal={k for k in hits if peaks.get(k) in (5,11)}
        self.assertEqual(len(frontal),4)
        self.assertEqual({k for k in frontal if max(map(float,rows[k][:2]))<5e-8},
                         {'rs55696509','rs2417867','rs17101923'})
        self.assertGreater(float(rows['rs10843092'][1]),5e-8)
