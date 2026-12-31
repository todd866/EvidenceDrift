import unittest
import numpy as np
import costs


class Costs(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(tuple(map(sum,zip(*costs.DATA))),(5003,3954))
        self.assertEqual(len(set(costs.KEYS)),24)

    def test_saturated(self):
        rows=list(costs.split_rows(2,2,{0,1},np.array([[1,1],[1,1]])))
        self.assertCountEqual(rows,[(2,1),(1,2)])

    def test_reject(self):
        with self.assertRaises(ValueError):
            costs.verify([(0,)*24]*1527,costs.CORE,302)
