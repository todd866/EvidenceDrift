from pathlib import Path
import unittest
from vaultmatch import compare


class Match(unittest.TestCase):
    def test_blind(self):
        for flag in (0,1):
            s = {5:(10,flag),11:(9,1-flag),1:(10,0),2:(11,1),3:(9,0)}
            self.assertEqual(compare(s,{5,11},{1}),(5,2,-1,flag,1))
            self.assertIsNone(compare(s,set(s),set()))

    def test_panel(self):
        lines = Path(__file__).with_name('vaultmatch.txt').read_text().splitlines()
        panels = [line.split()[1:] for line in lines[2:32]]
        self.assertEqual(sum(map(len,panels)),108)
        self.assertEqual(sum(x.endswith(':1') for row in panels for x in row),54)
        for line,peak,regions in zip(lines,[8,2],[[1,2,4,7,8,15],[1,2,5]]):
            ps = list(map(float,line.split()[-15:]))
            self.assertEqual(ps.index(min(ps))+1,peak)
            self.assertEqual([i for i,p in enumerate(ps,1) if p<5e-8],regions)

    def test_bounds(self):
        from itertools import product
        from contextlib import redirect_stdout
        from io import StringIO
        from vaultmatch import audit
        data = {'a':{5:(9,0),11:(9,1),2:(9,1)},
                'b':{11:(8,1),3:(8,0),4:(8,1)}}
        values = [sum(x) for x in product([1,0],[-1,0])]
        buf = StringIO()
        with redirect_stdout(buf):
            audit(data)
        self.assertIn(f"excess 2 {min(values)} {max(values)}",buf.getvalue())
