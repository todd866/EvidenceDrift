import unittest
from itertools import product
from pairwise import feasible, audit


class Pairwise(unittest.TestCase):
    def test_exhaustive(self):
        for sizes in product(range(4),repeat=4):
            groups = {}
            for cells in product(*(range(x+1) for x in sizes)):
                a,b,c,d = cells
                groups.setdefault((sum(cells),b+d,c+d),[]).append(cells)
            for margins,tables in groups.items():
                lo,hi = feasible(sizes,*margins)
                self.assertEqual((lo,hi),(min(tables),max(tables)))
                self.assertEqual(len(tables),hi[3]-lo[3]+1)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            feasible((1,1,1,1),2,2,2)
        with self.assertRaises(ValueError):
            audit((0,1,1,1),(0,0,0,0))
        with self.assertRaises(ValueError):
            audit((1,1,1,1),(1,2,0,0))
