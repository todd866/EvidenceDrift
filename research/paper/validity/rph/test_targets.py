import unittest
import targets as t


class TestTargets(unittest.TestCase):
    def test_witnesses(self):
        for overlap in (False,True):
            for high,reverse in (((1770,1054,100),False),((1590,1054,280),True)):
                bands = t.split(high)
                for band,total in zip(bands,t.ISS,strict=True):
                    self.assertEqual(tuple(map(sum,zip(*band))),total)
                    for r in band:
                        self.assertTrue(0 <= t.direct(r,overlap) <= 1)
                for pair,total in zip(zip(*bands),t.AGE,strict=True):
                    self.assertEqual(tuple(map(sum,zip(*pair))),total)
                y,_,o = bands[1]
                self.assertEqual(t.direct(o,overlap)>t.direct(y,overlap),reverse)

    def test_gaps(self):
        for overlap in (False,True):
            self.assertGreater(min(t.direct(r,overlap) for r in t.ISS)
                               - t.direct(t.AGE[-1],overlap), t.F(10,100))
        self.assertEqual(tuple(map(sum,zip(*t.AGE))),t.TOTAL)
        self.assertEqual(t.prefix(),(12456,14818))
