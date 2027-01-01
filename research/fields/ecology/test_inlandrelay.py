from itertools import product
import unittest
import numpy as np
from inlandrelay import MASK,N,send,evolve,simulate


class Relay(unittest.TestCase):
    def test_exact_outputs(self):
        coins=np.array(list(product([0,MASK],repeat=6)),dtype=np.uint32).T
        x=np.full((7,64),1<<9,dtype=np.uint32)
        y=evolve(x,coins)
        counts=np.bitwise_count(y)
        np.testing.assert_array_equal(np.bincount(counts[6]),[18,30,14,2])
        self.assertTrue(np.all(counts[2]==1))
        self.assertEqual(counts[3].sum(),80)
        for i in [2,6]:
            self.assertEqual([(y[i]>>k&1).sum() for k in (8,9,10)],[16,32,16])

    def test_barriers_and_mergers(self):
        self.assertEqual(send(1,0,0,MASK),1)
        self.assertEqual(send(1<<(N-1),0,MASK,0),1<<(N-1))
        self.assertEqual(send(8,0,MASK,0,True),8)
        self.assertEqual(send(8,0,MASK,0),16)
        self.assertEqual(send(5,0,1,4),2)

    def test_after_contact(self):
        out=list(simulate(np.ones((3,11,N)),2048,7))
        self.assertEqual([i for i,_,_ in out],[0,1,4])
        for (_,a,_),(_,b,w) in zip(out,out[1:]):
            self.assertTrue(np.all(w==1))
            self.assertTrue(np.all(b[2]<=a[2]))
            self.assertTrue(np.all((b[2]>0)==(a[2]>0)))
            np.testing.assert_array_equal(a[0],b[0])
