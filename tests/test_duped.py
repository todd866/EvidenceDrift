import json
import unittest

from evaluation.duped import compare


class Duped(unittest.TestCase):
    def test_cross_paper_match_and_status(self):
        ours = [{"id": "ST-test", "dois": ["10.1234/abc"], "status": "not_an_error"}]
        csv = b"finding,section,paper1_pmcid,paper1_doi,paper2_pmcid,paper2_doi\nx,dupes,PMC1,,PMC2,https://doi.org/10.1234/ABC\ny,dupes,PMC1,,,\n"
        a = compare(csv, ours)["sections"]["dupes"]
        self.assertEqual(
            (a["findings"], a["articles"], a["dois"], a["across_articles"]),
            (2, 2, 1, 1),
        )
        self.assertEqual(a["candidate_matches"][0]["status"], "not_an_error")
        data = [
            {
                "id": "x",
                "s": "dupes",
                "p": [{"id": "PMC1", "d": ""}, {"id": "PMC2", "d": "10.1234/abc"}],
            },
            {"id": "y", "s": "dupes", "p": [{"id": "PMC1", "d": ""}]},
        ]
        raw = ("const R=" + json.dumps(data)).encode()
        self.assertEqual(compare(raw, ours)["sections"]["dupes"], a)
        with self.assertRaises(ValueError):
            compare(raw + b";alert(1)", ours)
        with self.assertRaises(ValueError):
            compare(csv + b"x,dupes,PMC4,,,\n", ours)
        with self.assertRaises(ValueError):
            compare(b"wrong,columns", ours)
