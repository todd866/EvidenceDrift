import unittest
import numpy as np
from browpatch import measures
from browcounts import read, counts


def brute(trace,coords,selected,threshold):
    targets = set(selected)
    best = [0,0,0]
    for v in trace:
        active = set(np.flatnonzero(v>threshold))
        best[0] = max(best[0],len(targets & active))
        for index,size in enumerate((32,len(coords)),1):
            todo = active & set(range(size))
            while todo:
                stack = [todo.pop()]
                reached = set(stack)
                while stack:
                    point = coords[stack.pop()]
                    adjacent = {i for i in todo if abs(point-coords[i]).sum()==1}
                    todo -= adjacent
                    reached |= adjacent
                    stack.extend(adjacent)
                best[index] = max(best[index],len(targets & reached))
    return best


class Patch(unittest.TestCase):
    def test_graph(self):
        rng = np.random.default_rng(358)
        coords = np.indices((4,4,3)).reshape(3,-1).T
        for _ in range(5):
            rng.shuffle(coords)
            trace = rng.integers(0,4,(7,len(coords)))
            selected = rng.choice(32,13,replace=False)
            for cutoff in (0,1,2,3):
                self.assertEqual(measures(trace,coords,selected,cutoff),
                                 brute(trace,coords,selected,cutoff))

    def test_bridge(self):
        coords = np.array([(i,0,0) for i in range(33)])
        coords[[1,32]] = coords[[32,1]]
        t = np.zeros((2,33))
        t[0,[0,2]] = 2
        t[1,32] = 2
        ids = np.array([0,2])
        self.assertEqual(measures(t,coords,ids,1),[2,1,1])
        t[0,32] = 2
        self.assertEqual(measures(t,coords,ids,1),[2,1,2])

    def test_counts(self):
        old = read('browextent.txt')
        rows = np.loadtxt('browpatch.txt',skiprows=2)
        self.assertEqual(rows.shape,(648,11))
        self.assertEqual(len(set(map(tuple,rows[:,:8]))),648)
        for c,a,w,t,h,volume,n,threshold,total,back,full in rows:
            self.assertTrue(0<=back<=full<=total<=n<=volume)
            self.assertEqual(total,counts(old[c,a,w,t,h,n,'together'],threshold))

    def test_tilt(self):
        from patchsummary import read as load_counts
        rows = load_counts('browpatch.txt')
        for h in (.05,.1):
            for n in (25,32):
                for u in (.0117,.012):
                    for a,expected in [(0,[6,3,3]),(3,[5,4,4])]:
                        self.assertEqual(rows[640,a,1,15,h,n,u],expected)

    def test_surface_switch(self):
        from patchsummary import read as load_counts
        rows = load_counts('browpatch.txt')
        for a,expected in [(0,[14,7,11]),(3,[16,6,14])]:
            self.assertEqual(rows[384,a,0,0,.05,25,.01],expected)
