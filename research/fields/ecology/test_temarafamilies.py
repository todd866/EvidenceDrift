from itertools import product
import unittest
import numpy as np
from temarafamilies import chain,measure,paths,alternatives


class Networks(unittest.TestCase):
    def test_graph_threshold(self):
        for edges in product([1,2,3],repeat=6):
            w = np.zeros((4,4))
            w[np.triu_indices(4,1)] = edges
            w += w.T
            for budget in [1,2,3]:
                reach = w<=budget
                for _ in range(2):
                    reach = reach@reach
                self.assertEqual(chain(w)<=budget,reach.all())

    def test_separate_places(self):
        d = np.array([[0,3,6],[1,2,5],[3,0,3],[6,3,0]],float)
        np.testing.assert_array_equal(measure(d,np.ones(3,bool)),[3,3,3,3])
        d = np.array([[1,4],[1,5],[1,1],[5,1]],float)
        np.testing.assert_array_equal(measure(d,np.ones(2,bool)),[1,5,1,4])

    def test_alternative_locations(self):
        dry = np.ones((5,7),bool)
        dry[2,1:5] = False
        scales = [1,1]
        shore = dry & (np.indices(dry.shape)[1]==0)
        d,_ = paths(dry,scales,[[0,0],[1,0],[2,0],[4,0]])
        found = alternatives(dry,scales,shore,d,2)
        for loc in np.argwhere(dry):
            a,_ = paths(dry,scales,[loc])
            expected = all((shore&(d[j]<=2)&(a[0]<=2)).any() for j in [0,1,3])
            self.assertEqual(found[tuple(loc)],expected)
