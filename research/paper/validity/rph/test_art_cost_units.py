import unittest
from art_cost_units import matches, summarize


class Units(unittest.TestCase):
    def test_rounding(self):
        self.assertTrue(matches([1000,1001],1000))
        self.assertFalse(matches([1001],1000))
        self.assertFalse(matches([],0))

    def test_country_weighting(self):
        data = [('x','A',500),('x','A',1500),('y','A',2000)]
        self.assertEqual(summarize(data),[3,2,133.333,150,150,2,1,1,2])

    def test_snapshot(self):
        import os
        from pathlib import Path
        from art_cost_units import load, recover
        if not os.environ.get('ART_COST_ROOT'):
            self.skipTest('requires pinned external supplement')
        data = load(Path(os.environ['ART_COST_ROOT']))
        self.assertEqual(list(recover(data)),[{'Sudan':'AFR','Vietnam':'SEAR'}])
        self.assertEqual(summarize(data)[-4:],[15,8,10,10])
        self.assertEqual(sum(v[6]>100 for v in data),21)
        matched = [v for v in data if v[5]=='‡']
        self.assertEqual((len(matched),sum(v[6]>100 for v in matched)),(10,6))
