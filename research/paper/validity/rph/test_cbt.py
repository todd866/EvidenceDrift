import unittest
from cbt import BITS, CBT, network, stability, linear


def arm(bits=0,g=0):
    return (CBT[0],tuple((bits>>i)&1 for i in range(len(BITS))),g,0)


class Support(unittest.TestCase):
    def test_bridge(self):
        trials=[[arm(),arm(3)],[arm(3),arm(1)]]
        _,_,paths,direct=network(trials)
        self.assertTrue(paths[0])
        self.assertFalse(direct[0])
        self.assertEqual(stability(trials),(1,1,1,0,0,2,5))

    def test_replication(self):
        trials=[[arm(),arm(2,1)]]*2
        self.assertEqual(stability(trials),(2,2,1,4,4,0,0))
        self.assertEqual(stability(trials,4),(0,)*7)

    def test_interaction(self):
        trials=[[arm(),arm(1)],[arm(),arm(2)]]
        self.assertTrue(linear(trials,'main')[2][12])
        self.assertFalse(linear(trials,'pair')[2][12])
