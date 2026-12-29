import unittest

from evaluation.guideline_counts import candidates
from evaluation.guideline_use import prepare, prompts, rollup, votes


class Assignment(unittest.TestCase):
    def test_precursors(self):
        self.assertEqual(
            candidates(
                "805 patients without progression after 12 weeks were randomized",
                "805 patients received induction; 499 were randomly assigned",
            ),
            [("allocation", 805, 499)],
        )
        self.assertEqual(
            candidates(
                "1069 patients were randomized",
                "1564 patients were screened for eligibility, 1069 of whom were randomly assigned",
            ),
            [],
        )
        self.assertEqual(
            candidates("nearly 5000 persons", "We randomly assigned 5988 patients"),
            [("approximate population", 5000, 5988)],
        )
        self.assertEqual(
            candidates("about 6000 patients", "We randomly assigned 5988 patients"), []
        )
        self.assertEqual(
            candidates("805 subjects were enrolled", "499 were randomly assigned"), []
        )
        self.assertEqual(
            candidates("85% were randomized", "56 were randomly assigned"), []
        )


class Mask(unittest.TestCase):
    def setUp(self):
        self.trials = {
            "NCT00000001": {"reports": [11, 12], "industry": True, "value": "0.00015"},
            "NCT00000002": {"reports": [22], "value": "0.08"},
        }
        row = {
            "status": "identified",
            "mentions": [
                {"kind": "direct", "section": "Results", "excerpt": "NCT00000001 ⟦1⟧"}
            ],
        }
        self.cases, self.key = prepare(
            self.trials,
            {"100": {"found": {"11": row, "12": row}}},
            {11: {"title": "Paper"}, 12: {"title": "Paper 2"}},
        )
        self.screen = votes(self.cases, ["T001|T001.001|C|difference"])

    def test_mask(self):
        s = next(prompts(self.cases))
        for value in ("NCT00000001", "industry", "0.00015"):
            self.assertNotIn(value, s)
        self.assertIn("⟦1⟧", s)
        self.assertEqual(len(self.cases["T001"]), 2)

    def test_coverage(self):
        for bad in (
            [],
            ["T001|T001.003|C|yes"],
            ["T001|T001.001|C|yes"] * 2,
            ["T001|T001.002|X|no"],
        ):
            with self.assertRaises(ValueError):
                votes(self.cases, bad)

    def test_bounds(self):
        def run(checked, links):
            return rollup(
                self.trials,
                links,
                {100},
                self.key,
                self.cases,
                self.screen,
                self.screen,
                checked,
            )

        links = {11: {100}, 12: {100}, 22: {100}}
        got = run({"T001": "C"}, links)
        self.assertEqual(got["below"]["accepted"], 1)
        self.assertEqual(got["bounds"]["linked"]["need"], 2)
        self.assertEqual(got["bounds"]["linked"]["min_gap"], 0)
        self.assertEqual(run({}, links)["bounds"]["linked"]["min_gap"], -1)
        with self.assertRaises(ValueError):
            run({"T001": "R"}, links)
        with self.assertRaises(ValueError):
            run({}, dict(links) | {12: set()})
