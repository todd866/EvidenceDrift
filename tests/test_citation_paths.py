import json
import unittest
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

from defusedxml.ElementTree import fromstring
from evaluation.citation_editions import compare, relation
from evaluation.citation_fetch import group, one, validate
from evaluation.citation_follow import lookup
from evaluation.citation_paths import identify, labels, paths, signals


class Citations(unittest.TestCase):
    def test_forward_frame_must_be_exact(self):
        def download(url):
            return json.dumps(
                {
                    "hitCount": 1,
                    "resultList": {"result": [{"id": "12", "source": "MED"}]},
                }
            )

        self.assertEqual(lookup(["12"], "9", download)["reviews"]["12"]["seeds"], [9])
        for ids in ([], ["9"], ["13"], ["12", "13"], ["12", "12"], ["12 OR *"]):
            with self.assertRaises(ValueError):
                lookup(ids, "9", download)

    def test_excerpt_shows_the_correct_occurrence(self):
        x = '<xref ref-type="bibr" rid="r"><sup>9</sup></xref>'
        article = fromstring(
            "<article><p>Early "
            + x
            + " "
            + ("long " * 400)
            + "late <i>"
            + x
            + '</i> last.</p><ref id="r"/></article>'
        )
        first, last = paths(article, labels(article))["r"]
        self.assertIn("Early ⟦9⟧", first["excerpt"])
        self.assertIn("late ⟦9⟧ last.", last["excerpt"])
        self.assertLessEqual(len(last["excerpt"]), 1200)
        self.assertNotIn("Early", last["excerpt"])

    def test_open_copy_validation_and_cache(self):
        rec = {"pmc": "PMC123", "doi": "10.1/test", "types": [], "seeds": [2, 3]}
        xml = b'<article><front><article-meta><article-id pub-id-type="pmc">123</article-id><article-id pub-id-type="pmid">12</article-id></article-meta></front><body/></article>'
        self.assertEqual(group(rec), "multiple")
        self.assertEqual(group(dict(rec, types=["Guideline"])), "guidance")
        for val in [
            xml.replace(b"123", b"456"),
            xml.replace(b"pmid", b"paper"),
            xml.replace(b"<body/>", b""),
        ]:
            with self.assertRaises(ValueError):
                validate(val, 12, rec)
        with TemporaryDirectory() as t:
            p = Path(t)
            results = iter([b"<html/>", xml])
            state = one(p, "12", rec, lambda _: next(results))
            self.assertEqual(state["status"], "matched")
            self.assertEqual(len(state["attempts"]), 1)
            self.assertEqual(one(p, "12", rec, lambda _: self.fail()), state)
            self.assertEqual(
                one(p, "13", rec, lambda _: b"bad")["status"], "unavailable"
            )
            self.assertEqual(one(p, "14", dict(rec, pmc=None))["status"], "no_pmc")

    def test_numeric_ranges_require_endpoints_and_unbroken_labels(self):
        def examples(mid=2, sep="–"):
            root = fromstring(
                f'<article><body><p><xref ref-type="ref" rid="a">1</xref>{sep}<xref ref-type="bibr" rid="c">3</xref></p></body><back><ref id="a"><label>1</label></ref><ref id="b"><label>{mid}</label></ref><ref id="c"><label>3.</label></ref></back></article>'
            )
            return paths(root, labels(root))

        self.assertEqual(examples()["b"][0]["kind"], "range")
        self.assertEqual(examples()["a"][0]["kind"], "direct")
        self.assertNotIn("b", examples(4))
        self.assertNotIn("b", examples(sep=","))
        self.assertNotIn("b", examples(sep="— contrary to "))

    def test_identifier_conflict_and_year_screen(self):
        r = fromstring(
            '<article><xref ref-type="bibr" rid="a">1998</xref><xref ref-type="bibr" rid="a">1998</xref><ref id="a"><year>2008</year><pub-id pub-id-type="pmid">33</pub-id><pub-id pub-id-type="doi">10.2/ABC</pub-id></ref></article>'
        )
        refs = labels(r)
        self.assertEqual(signals(r, refs), [("a", "1998", "2008")])
        self.assertEqual(identify(refs, 33, "10.2/abc"), ("identified", "a"))
        self.assertEqual(identify(refs, 34, "10.2/abc")[0], "ambiguous")
        self.assertEqual(identify(refs, 34, "10.2/x")[0], "no_id")
        with self.assertRaises(ValueError):
            labels(fromstring('<r><ref id="x"/><ref id="x"/></r>'))

    def test_incomplete_group_cannot_rule_out_identity(self):
        a, b, c = [defaultdict(set, pmid={x}) for x in "123"]
        self.assertEqual(relation(a, [a, b]), "within")
        self.assertEqual(relation(a, [c, b]), "outside")
        self.assertEqual(relation(a, [c, defaultdict(set)]), "unresolved")
        a["doi"].add("x")
        b["doi"].add("x")
        self.assertEqual(relation(a, [b]), "conflict")

    def test_anchor_can_be_right_number_but_wrong_paper(self):
        flat = fromstring(
            '<article><xref rid="b2" ref-type="bibr">Study 2001</xref><ref id="b2"><pub-id pub-id-type="pmid">123</pub-id></ref></article>'
        )
        grouped = fromstring(
            '<article><xref ref-type="sec" rid="CD011689-bbs2-0002">Study 2001</xref><sec id="CD011689-bbs2-0002"><title>Study 2001 {published}</title><ref id="CD011689-bib-0003"><pub-id pub-id-type="pmid">234</pub-id></ref></sec></article>'
        )
        counts = compare(flat, grouped)["counts"]
        self.assertEqual((counts["outside"], counts["same_number"]), (1, 1))
