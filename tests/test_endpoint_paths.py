import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from defusedxml import ElementTree as ET

from evaluation.endpoint_links import records
from evaluation.endpoint_paths import locate
from evaluation.evidence_slots import inventory
from findings.checks.suture_profiles import compare


class EvidenceTrace(unittest.TestCase):
    def test_profiles(self):
        a = [0] * 26
        b = a.copy()
        b[3] = 1
        b[20] = 2
        self.assertEqual(
            compare([a, b], 1), {"matches": 1, "cross_arm": 1, "different_operation": 1}
        )
        b[6] = 10
        self.assertEqual(compare([a, b], 1)["matches"], 0)
        self.assertEqual(compare([[None] * 26] * 3, 1)["matches"], 0)

    def test_citation_is_not_replication(self):
        raw = """<article><body><table-wrap><label>Table 6</label><table><tr><td>Pain</td><td>2</td><td>
        <bold>Randomized Controlled Trial</bold><xref ref-type="bibr" rid="r">9</xref>
        <bold>Review</bold><xref ref-type="bibr" rid="r">9</xref></td></tr></table></table-wrap></body>
        <back><ref id="r"><label>9</label><pub-id pub-id-type="pmid">7</pub-id>
        <pub-id pub-id-type="doi">10.1/test</pub-id></ref></back></article>"""
        root = ET.fromstring(raw)
        result = inventory(root, "Table 6")[0]
        self.assertEqual(
            (result["entries"], result["distinct"], result["trials"]), (2, 1, ["r"])
        )
        self.assertEqual(
            locate(root, ["7"], {"7": {"doi": "10.1/test"}}), {"7": ["tr", "tr"]}
        )
        self.assertFalse(locate(root, ["7"], {"7": {"doi": "10.1/conflict"}}))
        for bad in [raw.replace(">2<", ">3<"), raw.replace('rid="r"', 'rid="missing"')]:
            with self.assertRaises(ValueError):
                inventory(ET.fromstring(bad), "Table 6")

    def test_repeated_page_and_cache(self):
        with TemporaryDirectory() as d:
            x = {
                "query": "test",
                "cursor": "*",
                "total": 2,
                "hits": [{"source": "MED", "id": "9"}],
                "next": "b",
            }
            y = dict(x, cursor="b", next=None)
            with (
                patch("evaluation.endpoint_links.fetch_page", side_effect=[x, y]),
                self.assertRaises(ValueError),
            ):
                list(records(Path(d), "test", True))
            with self.assertRaises(ValueError):
                list(records(Path(d), "test", False))
