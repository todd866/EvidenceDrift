from itertools import combinations_with_replacement,product
from statistics import mean,pstdev
import unittest
from crossstage import candidates,advance


class Stages(unittest.TestCase):
    def test_all_small_histograms(self):
        groups={}
        for row in combinations_with_replacement(range(5),7):
            key=sum(row),sum(i*i for i in row),row.count(4)
            groups.setdefault(key,set()).add(tuple(sum(v<k for v in row) for k in (1,2,3)))
        for (total,squares,done),expected in groups.items():
            avg=total/7
            sd=max(0,squares/7-avg**2)**.5
            self.assertEqual(set(candidates(7,avg,sd,done)),expected)

    def test_paths(self):
        rows=[[0,0,2,2,2,2,4],[0,1,2,2,2,3,4],[1,1,3,3,3,3,4]]
        stages=[list(candidates(7,mean(r),pstdev(r),r.count(4))) for r in rows]
        prev={(7,7,7):(0,0)}
        for states in stages:
            prev=advance(prev,states)
        sums=[sum(s[0] for s in path) for path in product(*stages)
              if all(all(a>=b for a,b in zip(u,v)) for u,v in zip(path,path[1:]))]
        self.assertEqual((min(sums),max(sums)),(min(v[0] for v in prev.values()),max(v[1] for v in prev.values())))

    def test_no_backward_jump(self):
        self.assertFalse(advance({(1,2,3):(0,1)},[(0,3,3)]))
