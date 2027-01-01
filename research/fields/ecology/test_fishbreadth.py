import unittest
from itertools import combinations_with_replacement
import numpy as np
from fishroles import designs, bound
from fishbreadth import metrics


class Breadth(unittest.TestCase):
    def test_roles(self):
        for closed in [False, True]:
            m = designs(closed)
            costs = metrics(m)
            for i, col in enumerate(m.T):
                attempted, harvested, received = [
                    {j for j in (6, 11) if col[j+k]} for k in (1, 2, 3)]
                self.assertEqual(costs['received_untried'][i], bool(received-attempted))
                self.assertEqual(costs['received_untried_categories'][i], len(received-attempted))
                both = len(harvested | received) == 2
                self.assertEqual(costs['added_second'][i], both and len(harvested)<2)
                self.assertEqual(costs['added_without_trying_both'][i], both and len(attempted)<2)
                if closed:
                    self.assertEqual(costs['use_both'][i], both)

    def test_two_households(self):
        for closed in [False, True]:
            m = designs(closed)
            row = np.array([2]+[2,1,1,1,0]*3)
            matches = [(i,j) for i,j in combinations_with_replacement(range(m.shape[1]),2)
                       if np.array_equal(m[:, i]+m[:, j], row)]
            for c in metrics(m).values():
                vals = [c[i]+c[j] for i,j in matches]
                np.testing.assert_array_equal(bound(m,row,c), [min(vals), max(vals)])
