import os
import unittest
from pathlib import Path
import numpy as np
from mandebrelay import (geometry,trips,RULES,INF,advance,blocks,options,chain,winner,
                          rotations,schedule)


class Relay(unittest.TestCase):
    def test_explicit_waits(self):
        for w in range(6):
            t=np.array([3,INF,2,1,1,2])
            a=np.array([[INF,1,8,3,INF,INF],[1,INF,3,4,5,6]])
            ref=np.full_like(a,INF)
            for i,j in zip(*np.where(a<INF)):
                for delay in range(w+1):
                    p=(j+2+delay)%6
                    x=(p+t[p])%6
                    ref[i,x]=min(ref[i,x],a[i,j]+2+delay+t[p])
            np.testing.assert_array_equal(advance(a,2,w,t),ref)

    def test_roster_boundary(self):
        def row(start,end,duty):
            return tuple(np.array([x]) for x in (start,end,1,duty))
        raw={(0,1):row(0,1,6),(1,2):row(4,5,7),(0,2):row(0,1,30)}
        self.assertEqual(rotations(raw,6,2,2),(5,5))
        self.assertEqual(rotations(raw,6,2,3),(3,5))

    def test_witness(self):
        g=geometry(Path(os.environ['HUB_DIR']),RULES[1])
        times,land=trips(g)
        n=300
        raw=blocks(times,land,48)
        opts=options(raw,n,1)
        self.assertIsNone(winner(chain(opts,n,6,0),n,6))
        crews,t,d,_,rows=winner(chain(opts,n,6,48),n,6)
        self.assertEqual(crews,6)
        self.assertEqual(t,rows[-1][3]-rows[0][2])
        self.assertEqual(d,sum(r[4]-r[2] for r in rows))
        next_time=rows[0][2]
        for i,(first,last,pick,drop,home,hold) in enumerate(rows):
            self.assertEqual((first,last,pick),(i+1,i+1,next_time))
            walk=land[i-1] if i else 0
            self.assertTrue(any(x+times[i,x%n]==drop for x in
                                range(pick+walk,pick+walk+(49 if i else 1))))
            self.assertTrue(any(x+times[-1-i,x%n]+walk==home for x in
                                range(drop+land[5],drop+land[5]+49)))
            self.assertLessEqual(home,pick+n)
            self.assertTrue(0<=hold<=48)
            next_time=drop+hold
        self.assertEqual(schedule(times,land,48).min(),INF)
        self.assertEqual(len(raw[0,6][0]),0)

    def test_whole_route(self):
        times,land=trips(geometry(Path(os.environ['HUB_DIR']),RULES[2]))
        y,_,_,d=blocks(times,land,48)[0,4]
        ref=np.full(300,INF)
        np.minimum.at(ref,y,d)
        np.testing.assert_array_equal(ref,schedule(times,land,48))
