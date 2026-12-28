import math
import unittest
from io import StringIO

from evaluation.source_pairs import Edge, bounds, load


class SourcePairs(unittest.TestCase):
    def setUp(self):
        self.rows = [
            Edge("A", "X", "a1", "x1", 0.6, 1),
            Edge("A", "Y", "a2", "y1", -0.1, 1),
            Edge("B", "X", "b1", "x2", 0.4, 1),
            Edge("B", "Z", "b2", "z1", -0.3, 5),
        ]

    def test_distinct_rows_can_still_reuse_a_trial(self):
        out = bounds(self.rows)
        # Four pairings by row, three by source. The apparently strongest one
        # would use X twice.
        self.assertEqual((out["selections"], out["pairs_per_selection"]), (3, 2))
        self.assertAlmostEqual(out["equal"]["max"]["log"], 0.15)
        self.assertEqual(out["precision"]["above"], 1)
        self.assertEqual(out["equal"]["above"], 2)
        self.assertEqual(out["precision"]["min"]["pairs"], [("a2", "y1"), ("b2", "z1")])
        self.assertAlmostEqual(out["precision"]["min"]["ratio"], math.exp(-1.6 / 6))

    def test_legitimate_repeats_are_alternatives(self):
        out = bounds([self.rows[0], Edge("A", "X", "a3", "x3", 0, 1)])
        self.assertEqual(out["selections"], 2)
        self.assertEqual(out["equal"]["ties"], 1)
        self.assertEqual(out["pairs_per_selection"], 1)

    def test_no_partial_conclusion(self):
        with self.assertRaisesRegex(ValueError, "search limit"):
            bounds(self.rows, max_steps=4)
        with self.assertRaisesRegex(ValueError, "no matching"):
            bounds([self.rows[0], self.rows[2]])
        self.assertIsNone(bounds([])["precision"]["min"])

    def test_large_problem_fails_explicitly(self):
        with self.assertRaisesRegex(ValueError, "too many left"):
            bounds(Edge(f"L{i}", f"R{i}", f"a{i}", f"b{i}", 0, 1) for i in range(501))

    def test_identity_validation(self):
        for other in [
            self.rows[0],
            Edge("X", "Z", "x2", "z1", 0.5, 1),
            Edge("A", "B", "x1", "b3", 0.5, 1),
            Edge(" ", "Z", "q", "z", 1, 1),
            Edge("C", "Z", "c", "z", float("nan"), 1),
            Edge("C", "Z", "c", "z", 0, 0),
        ]:
            with self.assertRaises(ValueError):
                bounds([self.rows[0], other])

    def test_csv(self):
        result = bounds(load(StringIO("left,right,a,b,delta,weight\nA,X,a,x,0.25,7\n")))
        self.assertEqual(result["precision"]["min"]["log"], 0.25)
        for text in (
            "",
            "left,right,a,b,delta,delta,weight\n",
            "left,right,a,b,delta,weight\nX,Y\n",
        ):
            with self.assertRaises(ValueError):
                bounds(load(StringIO(text)))
