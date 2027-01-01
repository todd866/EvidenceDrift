from itertools import combinations,product
import unittest
from temaratides import counts


def brute(grounds):
    # Explicit possibilities for one travelling message, then one reply.
    result = [0]*4
    for agenda in product(list(combinations(range(4),2)),repeat=4):
        states = {(0,False)}
        edges = []
        for t in range(4):
            new = states.copy()
            for group in grounds:
                here = {i for i in range(4) if t in agenda[i] and group&(1<<i)}
                edges.append(here)
                for carrier,answered in states:
                    if carrier in here:
                        for recipient in here:
                            new.add((recipient,answered or 3 in here))
            states = new
        seen = {0}
        for _ in range(3):
            for e in edges:
                if e&seen:
                    seen |= e
        result[0] += 1
        result[1] += 3 in seen
        result[2] += (3,True) in states
        result[3] += (0,True) in states
    return tuple(result)


class Timing(unittest.TestCase):
    def test_explicit_messages(self):
        for g in [(7,12),(7,14),(3,6,12)]:
            self.assertEqual(counts([g]*4,[15]*4,[2]*4),brute(g))

    def test_no_same_window_jump(self):
        self.assertEqual(counts([(7,14)],[1]*4,[1]*4),(1,1,0,0))

    def test_three_windows(self):
        self.assertEqual(counts([(7,),(12,),(7,)],[7]*4,[3]*4),(1,1,1,1))
        self.assertEqual(counts([(12,),(7,),(7,)],[7]*4,[3]*4),(1,1,0,0))
