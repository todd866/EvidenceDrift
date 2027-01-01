import unittest
from itertools import combinations, product
from inlandlimpets import cover, excess, thickness


class Geometry(unittest.TestCase):
    def test_brute_partition(self):
        for heights in product(range(3), repeat=4):
            pts = [(i%2,i//2,z) for i,z in enumerate(heights)]
            for angle in [0,30,50]:
                for w in [0,0.5,1]:
                    bad = [(i,j) for i,j in combinations(range(4),2)
                           if excess(pts[i],pts[j],angle)>w]
                    best = min(max(labels)+1 for labels in product(range(4),repeat=4)
                               if all(labels[i]!=labels[j] for i,j in bad))
                    self.assertEqual(cover(pts,angle,w),best)

    def test_boundary_and_duplicate(self):
        p = [(0,0,1),(0,0,2),(0,0,1)]
        self.assertEqual(thickness(p,25),1)
        self.assertEqual(cover(p,25,1),1)
        self.assertEqual(cover(p,25,.999),2)
