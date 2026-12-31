import unittest
import grammar as g


class TestGrammar(unittest.TestCase):
    def test_exhaustive(self):
        self.assertEqual(g.verify(), (216, 4681))

    def test_equal_values(self):
        self.assertEqual(len(g.decode(["001"], ["001"], 0)), 2)

    def test_inconsistent(self):
        self.assertEqual(g.decode(["000"] * 5), [])
        with self.assertRaises(ValueError):
            g.decode(["100"])
        with self.assertRaises(ValueError):
            g.decode(["1?0"] * 5)
