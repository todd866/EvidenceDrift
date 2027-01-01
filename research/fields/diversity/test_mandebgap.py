import os
import unittest
from pathlib import Path
import numpy as np
from scipy.sparse.csgraph import connected_components
from mandebgap import load,graph,route,solve,RULES


class Gaps(unittest.TestCase):
    def test_shortest_among_ties(self):
        d=np.array([[0,9,3,3],[9,0,3,2],[3,3,0,1],[3,2,1,0]],float)
        self.assertEqual(solve(d,np.ones(4,bool)),(3,5,[0,3,1]))

    def test_cut(self):
        z,levels=load(Path(os.environ['HUB_DIR']))
        for level in levels[55]:
            g=graph(z,level)
            d,_,area,height=g
            for rule in RULES:
                best,total,path=route(g,rule)
                keep=(area>=rule[0])&(height>=rule[1])
                keep[:2]=True
                self.assertTrue(keep[path].all())
                legs=d[path[:-1],path[1:]]
                self.assertEqual(max(legs),best)
                self.assertAlmostEqual(sum(legs),total)
                # Independent certificate: all shorter edges stay inside
                # or outside the component containing the African mainland.
                hops=(d<best)&keep[:,None]&keep[None,:]
                _,labels=connected_components(hops,directed=False)
                side=labels==labels[0]
                self.assertFalse(side[1])
                self.assertFalse(hops[side][:,~side].any())

    def test_central(self):
        z,levels=load(Path(os.environ['HUB_DIR']))
        g=graph(z,levels[55][1])
        self.assertEqual([round(float(route(g,r)[0]),2) for r in RULES],
                         [3.58,3.58,4.12,8.08])
