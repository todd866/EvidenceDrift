from itertools import combinations
import os
import unittest
from soqotra import load,graph,multiple,Path,timeline


class Audit(unittest.TestCase):
    def test_graph(self):
        # Exhaustively compare the search with enumeration on every five-node graph.
        keys=list(range(5))
        edges=[frozenset(e) for e in combinations(keys,2)]
        subsets=[set(g) for n in range(6) for g in combinations(keys,n)]
        for mask in range(1<<len(edges)):
            p={e:0. if mask>>i&1 else 1. for i,e in enumerate(edges)}
            expect=max(len(g) for g in subsets if all(v or not e<=g for e,v in p.items()))
            self.assertEqual(graph(keys,p,.01)[2],expect)

    def test_span(self):
        self.assertEqual(timeline([1762,1168,668]),(668,1762,594,500))

    def test_panel(self):
        s,d,site,p,tested=load(Path(os.environ['SOQOTRA_DIR']))
        keys=[k for k in s if s[k][1]=='Yes']
        self.assertEqual(len(set(keys)&set(d)),16)
        self.assertEqual(multiple(keys,p)[2:],(0,0))
        self.assertEqual(graph(keys,p,.01)[::2],(30,20))
        self.assertEqual(sum(r[20]>=1660 for r in d.values()),1)
        self.assertTrue(all(r[20]>=641 and (r[21]<=1220 or r[20]>=1660) for r in d.values()))
