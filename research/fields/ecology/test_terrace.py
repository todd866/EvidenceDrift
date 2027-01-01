import unittest
from terrace import catalogue, rows, group, places, all_early, F

class Terrace(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual(group(rows), (1245,71,15,56,113740))
        self.assertEqual(sum(len(s.split()) for s in places.values()),10)
        self.assertEqual(sum(s in catalogue[k] for k,v in places.items() for s in v.split()),7)
        self.assertEqual(sum(map(sum,catalogue[22].values())),7142)
        self.assertEqual(sum(map(sum,catalogue[21].values())),38294)

    def test_sensitivity(self):
        self.assertEqual([x for x in range(14) if F(34+x,520)<F(50-x,725)], [0,1])
        self.assertLess(all_early(4), F(1,20))
        self.assertGreater(all_early(4,F(1,2)), F(1,20))
