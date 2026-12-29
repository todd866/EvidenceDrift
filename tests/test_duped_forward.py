import json
import unittest

from evaluation.duped_forward import analyse


def _blob(rows):
    return b"const R=" + json.dumps(rows).encode("utf-8")


def _rec(refs, index_match=False, title_match=False, retracted=False):
    return {
        "types": ["Review"],
        "title": "T",
        "refs": refs,
        "pmc": "PMC9",
        "doi": "10.1/r",
        "index_match": index_match,
        "title_match": title_match,
        "retracted": retracted,
    }


class DupedForwardAnalyseTests(unittest.TestCase):
    def test_analyse_counts_candidates_and_filters(self):
        content = _blob(
            [
                {
                    "id": "f1",
                    "s": "dupes",
                    "p": [
                        {"id": "PMC3", "m": "30", "d": "10.1/c"},
                        {"id": "PMC1", "m": "10", "d": "10.1/a"},
                    ],
                },
                {
                    "id": "f2",
                    "s": "dupes",
                    "p": [
                        {"id": "PMC1", "m": "10", "d": "10.1/a"},
                        {"id": "PMC2", "m": "20", "d": "10.1/b"},
                    ],
                },
                {
                    "id": "f3",
                    "s": "other",
                    "p": [{"id": "PMC8", "m": "80", "d": "10.1/o"}],
                },
            ]
        )
        edges = {30: [101], 20: [101, 102, 103, 104], 10: [101, 102, 103, 104, 105]}
        records = {
            101: _rec([30, 10, 999], index_match=True),
            102: _rec([20, 10], title_match=True, retracted=True),
            103: _rec([10, 20]),
            105: _rec([10], index_match=True),
        }
        res = analyse(content, edges, records)
        self.assertEqual((res["seeds"], res["citations"], res["citing"]), (3, 10, 5))
        self.assertEqual((res["multiple"], res["missing"]), (4, 1))
        cands = res["candidates"]
        self.assertEqual(set(cands), {101, 102})
        self.assertEqual(cands[101]["seeds"], [10, 20, 30])
        self.assertEqual(cands[101]["confirmed"], [10, 30])
        self.assertFalse(cands[101]["retracted"])
        self.assertEqual(cands[102]["seeds"], [10, 20])
        self.assertEqual(cands[102]["confirmed"], [10, 20])
        self.assertTrue(cands[102]["retracted"])

    def test_invalid_inputs_raise_value_error(self):
        r1 = {"id": "f1", "s": "dupes", "p": [{"id": "PMC1", "m": "10", "d": "10.1/a"}]}
        cases = [
            (
                "pmid_mismatch",
                [
                    r1,
                    {
                        "id": "f2",
                        "s": "dupes",
                        "p": [{"id": "PMC2", "m": "10", "d": "10.1/a"}],
                    },
                ],
                {10: [101]},
            ),
            (
                "pmcid_mismatch",
                [
                    r1,
                    {
                        "id": "f2",
                        "s": "dupes",
                        "p": [{"id": "PMC1", "m": "20", "d": "10.1/b"}],
                    },
                ],
                {10: [101], 20: [101]},
            ),
            (
                "incomplete_coverage",
                [
                    r1,
                    {
                        "id": "f2",
                        "s": "dupes",
                        "p": [{"id": "PMC2", "m": "20", "d": "10.1/b"}],
                    },
                ],
                {10: [101]},
            ),
            ("duplicate_links", [r1], {10: [101, 101]}),
        ]
        for name, rows, edges in cases:
            with self.subTest(case=name), self.assertRaises(ValueError):
                analyse(_blob(rows), edges, {})


class FullTextLocationTests(unittest.TestCase):
    def test_article_identity_and_missing_anchors(self):
        import gzip
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from unittest.mock import patch

        from evaluation.duped_forward import locate

        raw = b"""<article><front><article-meta><article-id pub-id-type="pmc">9</article-id>
        <article-id pub-id-type="pmid">101</article-id></article-meta></front>
        <body><table-wrap><table><tr><td><xref ref-type="bibr" rid="a">1</xref></td></tr></table></table-wrap></body>
        <back><ref-list><ref id="a"><pub-id pub-id-type="pmid">10</pub-id></ref>
        <ref id="b"><pub-id pub-id-type="pmid">20</pub-id><pub-id pub-id-type="doi">10.1/other</pub-id></ref></ref-list></back></article>"""
        papers = {k: {"doi": f"10.1/{k}", "findings": [str(k)]} for k in (10, 20, 30)}
        r = {**_rec([10, 20]), "seeds": list(papers)}
        report = {"candidates": {101: r}}
        with (
            TemporaryDirectory() as tmp,
            patch("evaluation.duped_forward.one", return_value={"status": "matched"}),
        ):
            folder = Path(tmp)
            (folder / "101.xml.gz").write_bytes(gzip.compress(raw))
            locate(folder, papers, report)
            m = r["mentions"]
            self.assertEqual(m[10]["locations"][0]["block"], "tr")
            self.assertEqual(m[20]["state"], "ambiguous")
            self.assertEqual(m[30]["state"], "no_id")
            self.assertEqual(m[20]["locations"] + m[30]["locations"], [])
            r["pmc"] = "PMC88"
            with self.assertRaises(ValueError):
                locate(folder, papers, report)
