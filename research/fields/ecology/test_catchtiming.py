import unittest
from catchtiming import F, score, classify, viable, median, pact, schedules


class Timing(unittest.TestCase):
    def test_schedules(self):
        self.assertEqual(len(set(schedules())), 105)
        rows = classify([(4,) * 7] * 4, median)
        self.assertEqual(rows, [(0,) * 7] * 4)
        self.assertEqual(viable(rows, F(3, 4)), (0, 0))

    def test_rotating(self):
        rows = [(1, -1, 0, 0, 0, 0, 0), (1, 0, -1, 0, 0, 0, 0)]
        rows += [tuple(-x for x in r) for r in rows]
        fixed, flex = score(rows)
        self.assertEqual((max(fixed.values()), flex), (2, 4))
        self.assertEqual(viable(rows, F(3, 4)), (2, 4))
        self.assertEqual(viable(rows, F(1, 2)), (0, 0))

    def test_threshold(self):
        for a in range(1, 17):
            for b in range(1, 18 - a):
                ok = pact(2, F(a, a + b), F(a + b, 17), F(3, 4))[0]
                self.assertEqual(ok, 3 * (a + b + min(a, b)) >= 17)
