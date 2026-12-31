from datetime import date
import os
from pathlib import Path
import unittest
from roots import read, visible, options, PANEL


class TestPlants(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = read(Path(os.environ["ROOTS_CSV"]).read_bytes())

    def test_input(self):
        with self.assertRaises(ValueError):
            read(b"other")
        for (ds,us),_ in self.data.values():
            self.assertEqual(len(set(ds)),18)
            self.assertTrue(all(None not in row for row in us.values()))
        self.assertEqual(visible({'a':[1,10],'b':[1,11]},0),{'a'})

    def test_overlap(self):
        (d,a),(e,b) = (self.data[k][0] for k in ('Sand','Strandveld'))
        shared = set(d)&set(e)
        self.assertEqual(len(shared),14)
        union = {t:visible(a,d.index(t))|visible(b,e.index(t)) for t in shared}
        self.assertEqual(len(set.union(*union.values())),18)
        core = {'Watsonia fourcadei','Rhoicissus digitata'}
        self.assertEqual(set.intersection(*union.values()),core)
        self.assertEqual([t for t,s in union.items() if s==core],[date(2012,3,18)])
        self.assertEqual(sum(not s & PANEL for s in union.values()),4)

    def test_aboveground(self):
        for k,n in [('Sand',1),('Strandveld',2)]:
            d,x = self.data[k][1]
            self.assertEqual(d[16],date(2012,3,18))
            self.assertEqual(len(visible(x,16)),n)
            self.assertFalse(any(row[16] is None for row in x.values()))

    def test_panel(self):
        counts = [sum(bool(s & PANEL) for s in options(us)) for (_,us),_ in self.data.values()]
        self.assertEqual(counts,[18,18,0,14])
