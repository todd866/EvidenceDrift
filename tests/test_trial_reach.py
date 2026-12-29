import importlib.util
import unittest
from itertools import product

from evaluation.trial_matching import admissible, envelope
from evaluation.trial_reach import classify, standardize, weights, year


def trial(reports, value=".01"):
    return {
        "reports": reports,
        "value": value,
        "industry": False,
        "cells": ["2020", "2", 1],
    }


def topic(mesh, n=40):
    return {
        "protocolSection": {
            "designModule": {"enrollmentInfo": {"type": "ACTUAL", "count": n}}
        },
        "derivedSection": {"conditionBrowseModule": {"meshes": [{"id": mesh}]}},
    }


class Reach(unittest.TestCase):
    def setUp(self):
        self.trials = {"a": trial([1, 2]), "b": trial([3], ".2"), "c": trial([])}
        self.seeds = {i: {"pubdate": "2020 Mar"} for i in range(1, 4)}
        self.links = {1: {2, 4, 5}, 2: {1, 4, 6}, 3: {4, 7}}
        self.citing = {
            4: {
                "pubtype": ["Meta-Analysis", "Guideline"],
                "epubdate": "2022 Jan",
                "pubdate": "2023",
            },
            5: {"pubtype": ["Review"]},
            7: {
                "pubtype": ["Systematic Review", "Retracted Publication"],
                "pubdate": "2023",
            },
        }
        self.rows = list(classify(self.trials, self.links, self.seeds, self.citing))

    def test_source_units(self):
        a, b, c = [r["stages"] for r in self.rows]
        self.assertEqual(a["any"], {4, 5, 6})
        self.assertEqual(a["unknown"], {6})
        self.assertEqual(a["review"], a["guide"])
        self.assertEqual(b["review"], {4, 7})
        self.assertEqual(b["active_review"], {4})
        self.assertEqual(b["early"], {4})
        self.assertEqual(year({"pubdate": "undated"}), None)
        self.assertFalse(c["any"])
        self.assertEqual(
            weights(self.rows, "review"),
            {"unique": 2, "edges": 3, "low_edges": 1, "fractional_low": 0.25},
        )

    def test_cells(self):
        self.assertEqual(standardize(self.rows)["review"], [0.5, 1.0])
        self.assertEqual(standardize(self.rows, True)["review"], [1.0, 1.0])
        self.assertEqual(standardize(self.rows[:1]), {})

    def test_ambiguous(self):
        for t in [trial([1]), trial([], ".05")]:
            with self.assertRaises(ValueError):
                list(
                    classify(
                        dict(self.trials, d=t), self.links, self.seeds, self.citing
                    )
                )

    def test_support(self):
        topics = {"a": topic("X"), "b": topic("X", 80)}
        self.assertEqual(admissible(self.rows, topics), {"a": ["b"]})
        for b in [topic("X", 81), topic("Y")]:
            self.assertEqual(admissible(self.rows, dict(topics, b=b)), {"a": []})

    @unittest.skipUnless(importlib.util.find_spec("scipy"), "requires SciPy")
    def test_all_small_graphs(self):
        # Independently enumerate each feasible assignment, including dummies and ties.
        values = {"a": 3, "b": 2, "c": 1, "x": 2, "y": 1}
        for flags in product([False, True], repeat=6):
            adj = {
                a: [b for j, b in enumerate("xy") if flags[2 * i + j]]
                for i, a in enumerate("abc")
            }
            opts = []
            for assignment in product(*[row + [None] for row in adj.values()]):
                used = [k for k in assignment if k]
                if len(set(used)) != len(used):
                    continue
                ds = [values[a] - values[b] for a, b in zip(adj, assignment) if b]
                wins = sum(d > 0 for d in ds)
                opts.append((len(ds), wins, wins - sum(d < 0 for d in ds)))
            n = max(opts)[0]
            best = [v for v in opts if v[0] == n]
            got = envelope(adj, values)
            self.assertEqual(n, got["pairs"])
            for i, key in [(1, "wins"), (2, "excess")]:
                self.assertEqual(
                    got[key], [fn(v[i] for v in best) for fn in (min, max)]
                )


class Guidance(unittest.TestCase):
    def test_disjoint_coverage(self):
        from evaluation.trial_guidance import coverage

        result = coverage(
            {
                1: {
                    "status": "open",
                    "found": {
                        2: {
                            "status": "identified",
                            "mentions": [{"kind": "direct"}, {"kind": "range"}],
                        },
                        3: {"status": "identified", "mentions": []},
                        4: {"status": "ambiguous", "mentions": []},
                    },
                },
                5: {"status": "unavailable"},
            }
        )
        self.assertEqual(
            dict(result),
            {
                "open": 1,
                "identified": 2,
                "inline": 1,
                "direct": 1,
                "ambiguous": 1,
                "unavailable": 1,
            },
        )

    def test_trial_coverage(self):
        from evaluation.trial_guidance import trial_coverage

        found = {
            1: {"status": "identified", "mentions": [{"kind": "range"}]},
            2: {"status": "identified", "mentions": [{"kind": "direct"}]},
            "3": {"status": "ambiguous", "mentions": []},
        }
        trials = {"a": trial([1, 2]), "b": trial([3], ".7")}
        self.assertEqual(
            trial_coverage({"g": {"found": found}, "h": {"found": found}}, trials),
            {
                "below": {"identified": 1, "inline": 1, "direct": 1, "open": 1},
                "above": {"open": 1},
            },
        )


class ResponsePlot(unittest.TestCase):
    def test_ranking(self):
        from evaluation.response_plot import check

        rows = check()
        self.assertEqual(
            [round(float(x), 2) for _, x in rows], [1.43, 1.08, 2.45, 1.30]
        )
        self.assertEqual(min(rows), max(rows, key=lambda r: r[1]))
