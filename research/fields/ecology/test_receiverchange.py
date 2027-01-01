from itertools import permutations, product
import unittest
from receiverchange import centered, dot, errors, reference


class Receiver(unittest.TestCase):
    def test_reference(self):
        blocks = [([1,1,3],[2,4,0]),([0,2,5],[2,2,3])]
        def score(ys):
            return sum(dot(centered(x),centered(y)) for (x,_),y in zip(blocks,ys))
        observed = score([y for x,y in blocks])
        scores = [score(ys) for ys in product(*(permutations(y) for x,y in blocks))]
        self.assertEqual(reference(blocks)[2:],(sum(abs(s)>=abs(observed) for s in scores),36))

    def test_held_out(self):
        blocks = [([1,2,3],[4,6,8]),([4,5,6],[10,12,14])]
        self.assertEqual(errors(blocks,1),(116,0))
        blocks[1] = ([4,5,6],[11,13,15])
        self.assertEqual(errors(blocks,1)[1],3)

    def test_between_sessions(self):
        blocks = [([1,2,3],[3,2,1]),([50,51,52],[52,51,50])]
        self.assertEqual(reference(blocks)[:2],(-1,-1))
