from itertools import product
from unittest import TestCase
import pandas as pd
from camps import bounds, partition, contacts, links, Q, median


class Camps(TestCase):
    def test_bounds(self):
        for known in ([1,2,3],[1,1,2,4]):
            _,_,lo,hi = bounds(list(known)+[None,None])
            vals = [median(list(known)+list(pair)) for pair in product(range(8),repeat=2)]
            self.assertEqual((lo,hi),(min(vals),max(vals)))

    def test_mix(self):
        t = pd.DataFrame(dict(near=[True]*3+[False]*3,group=[1,1,2,1,2,2],
                              spec=[True,True,False,True,False,False],w=[1]*6))
        self.assertEqual(partition(t,["group"],"w"),(1/3,0))

    def test_meet(self):
        for r in range(4):
            cases = list(product((0,1),repeat=6-r))
            self.assertEqual(contacts(3,r,Q(1,2)),
                tuple(Q(sum(any(x[:k]) for x in cases),len(cases)) for k in (6-r,r)))

    def test_links(self):
        self.assertEqual(links(4,2,1,2,4),(1,Q(1,4),1,Q(1,2),Q(3,2)))
