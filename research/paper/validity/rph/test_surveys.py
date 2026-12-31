import unittest
from surveys import UP, DOWN, CONTROL, PRIMARY, SECONDARY, replay, realize


class Surveys(unittest.TestCase):
    def test_opposite_signs(self):
        self.assertGreater(replay(UP,PRIMARY)[0],0.16)
        self.assertLess(replay(DOWN,PRIMARY)[0],-0.09)
        self.assertGreater(replay(CONTROL,SECONDARY)[0],0)

    def test_reject(self):
        with self.assertRaises(ValueError):
            replay((DOWN[0],UP[1]),PRIMARY)
        with self.assertRaises(ValueError):
            realize((0,0,2),(1,2))
