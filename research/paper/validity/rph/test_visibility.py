import unittest
from visibility import risk, limits


class VisibilityTests(unittest.TestCase):
    def test_rank(self):
        def order(intercept):
            return sorted(((a,f) for a in range(101) for f in (0,1)),
                          key=lambda p:risk(*p,intercept))
        self.assertEqual(order(True),order(False))
        for a in range(12,84):
            for f in (0,1):
                self.assertLess(risk(a,f),.5)
                self.assertGreater(risk(a,f,False),.5)

    def test_mortality(self):
        self.assertGreater(limits(44,810,815)[0],limits(33,1317,1336)[1])
        self.assertGreater(limits(44,810+234,1049)[0],limits(33,1317,1336)[1])
        self.assertGreater(limits(28,520,815)[1],limits(117,1211,1336)[0])
        self.assertLess(limits(28,520,815)[0],limits(117,1211,1336)[1])
        with self.assertRaises(ValueError):
            limits(28,20,815)
