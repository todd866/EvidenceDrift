import unittest
from types import SimpleNamespace

from evaluation.notice_citations import compare
from evaluation.notice_targets import join, paired, quotes

N = "10.1234/notice"
D = "10.1234/paper"


def replay(*refs):
    return compare(
        [{"RetractionDOI": N, "OriginalPaperDOI": D, "RetractionNature": "Retraction"}],
        [{"DOI": N}],
        [{"DOI": N.upper(), "Cited Problematic Papers": ref} for ref in refs],
    )


class Roles(unittest.TestCase):
    def test_unique_pairs(self):
        c, e = replay(D + " • " + D, D.upper())
        self.assertEqual(
            (c["linked_pairs"], c["only_and_annulled"], c["rows"]), (1, 1, 2)
        )
        self.assertEqual(e[N]["hits"], [D])

    def test_partial_and_malformed(self):
        for extra in ["10.9999/third", "unparsed", ""]:
            c, _e = replay(D, extra)
            self.assertEqual(c["linked_pairs"], 1)
            self.assertEqual(c["only_targets"], 0)

    def test_self_update(self):
        c, e = compare(
            [
                {
                    "RetractionDOI": N,
                    "OriginalPaperDOI": N,
                    "RetractionNature": "Retraction",
                }
            ],
            [{"DOI": N}],
            [{"DOI": N, "Cited Problematic Papers": N}],
        )
        self.assertFalse(e)
        self.assertEqual(c["annulled_citing"], 1)

    def test_role(self):
        self.assertTrue(quotes("WITHDRAWN: Letter to the Editor on “Topic”", "Topic."))
        self.assertFalse(quotes("WITHDRAWN: Topic", "Topic"))
        self.assertFalse(
            quotes("WITHDRAWN: Letter to the Editor on Topic Given", "Topic")
        )
        self.assertFalse(quotes("WITHDRAWN: Letter to the Editor on", ""))

    def test_require_reciprocity(self):
        n = SimpleNamespace(links={("RetractionOf", 1)})
        a = SimpleNamespace(links=set(), types={"Retracted Publication"})
        with self.assertRaises(ValueError):
            paired({1: (a, "A")}, {2: (n, "B")})
        a.links.add(("RetractionIn", 2))
        self.assertEqual(len(paired({1: (a, "A")}, {2: (n, "B")})), 1)

    def test_ambiguous(self):
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            join(
                [{"id": "1", "doi": D}, {"id": "2", "doi": D.upper()}],
                [],
                [{"source": "annulled", "doi": D}],
            )

    def test_edges(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory

        with TemporaryDirectory() as root:
            f = Path(root) / "check"
            compare(
                [
                    {
                        "RetractionDOI": N,
                        "OriginalPaperDOI": D,
                        "RetractionNature": "Retraction",
                    }
                ],
                [{"DOI": N}, {"DOI": D}],
                [
                    {"DOI": N, "Cited Problematic Papers": D + " • ???"},
                    {"DOI": D, "Cited Problematic Papers": N},
                ],
                f,
            )
            self.assertEqual(f.read_text().splitlines(), ["T?", "O"])

    def test_sample_stability(self):
        from evaluation.notice_sample import select

        row = {"hits": [D], "annulled": True, "other": [], "incomplete": False}
        records = {
            N: row,
            D: row,
            "10.1234/bad": dict(row, incomplete=True),
            "10.1234/mixed": dict(row, other=[N]),
        }
        self.assertEqual(set(select(records)), {N, D})
        self.assertEqual(
            select(records, 1), select(dict(reversed(list(records.items()))), 1)
        )
