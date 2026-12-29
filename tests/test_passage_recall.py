import unittest

from evaluation.hazard_pairs import pairs
from evaluation.kidney_retrieval import panel, queries
from evaluation.passage_recall import design, evaluate, parse


class Recall(unittest.TestCase):
    def setUp(self):
        self.cases = {
            c: {c + ".1": [title, "Methods", "direct", "statement ⟦2⟧"]}
            for c, title in [
                ("A", "kidney disease"),
                ("B", "kidney risk"),
                ("C", "other topic"),
            ]
        }
        self.blocks, self.ledger = design(
            self.cases, {c: c + ".1" for c in self.cases}, {"A"}
        )
        self.votes = {a: ("Q" if i == j else "X") for a, (i, j) in self.ledger.items()}

    def test_pairing(self):
        self.assertEqual(len(self.ledger), 6)
        self.assertIn(["A.1", "B.1"], self.ledger.values())
        for b in self.blocks:
            self.assertEqual(len({self.ledger[k][0] for k in b}), 3)
        lines = [a + "|" + c + "|assessment" for a, c in self.votes.items()]
        self.assertEqual(parse(lines, self.ledger), self.votes)
        for bad in [lines[:-1], lines + [lines[0]]]:
            with self.assertRaises(ValueError):
                parse(bad, self.ledger)

    def test_grouping(self):
        def run(accepted):
            return evaluate(
                self.cases,
                self.ledger,
                self.votes,
                {"A"},
                accepted,
                {"A": True, "B": True, "C": False},
            )

        self.assertEqual(run({"B.1"})["below"]["combined"], 2)
        self.assertFalse(run({"B.1"})["above"]["combined"])
        with self.assertRaises(ValueError):
            run({"A.1"})
        self.cases["B"]["B.1"][2] = "range"
        with self.assertRaises(ValueError):
            run({"B.1"})

    def test_retrieval(self):
        self.assertEqual(len(set(queries())), 24)
        rows = list(panel(["renal", "kidney risk reduction", "none"], [0, 1]))
        self.assertEqual(rows[0][1:], (1, "28", "both"))
        self.assertTrue(all(x[3] == "both" for x in rows))
        with_context = list(
            panel(["renal", "kidney risk reduction", "none"], [0, 1], radius=1)
        )
        self.assertEqual(with_context[0][2], "both")

    def test_hazard(self):
        for line, delta in [
            ("Risk reduced by 18% (HR, 0.72)", 10),
            ("25% lower (HR 0.75)", 0),
            ("increased 12% (HR: 1.12)", 0),
        ]:
            (pair,) = pairs(line)
            self.assertEqual(float(pair["gap"]), delta)
        self.assertEqual(list(pairs("Events occurred in 25% vs 20% (HR 0.70)")), [])
        self.assertEqual(list(pairs("A 95% CI (HR 0.70)")), [])

    def test_distinguish_controls(self):
        from evaluation.passage_recall import similarity_table

        for k, (pid, title) in self.ledger.items():
            if pid == "A.1" and title != pid:
                self.votes[k] = "D"
        got = evaluate(
            self.cases,
            self.ledger,
            self.votes,
            {"A"},
            set(),
            {"A": True, "B": True, "C": False},
        )
        self.assertEqual(got["below"]["fresh"], 1)
        self.assertEqual(got["below"]["passes_swap"], 0)
        self.assertEqual(
            similarity_table(self.cases, self.ledger, self.votes)[3], {"X": 2, "D": 1}
        )

    def test_scope(self):
        from evaluation.kidney_retrieval import anchored

        xml = b"""<article><body><p><xref rid="a b"/> report</p><p>finding</p><p><xref rid="bb"/></p></body><back><ref id="b"><pub-id pub-id-type="pmid">7</pub-id></ref></back></article>"""
        self.assertEqual(anchored(xml, "7"), [0])
        with self.assertRaises(ValueError):
            anchored(xml, "8")
