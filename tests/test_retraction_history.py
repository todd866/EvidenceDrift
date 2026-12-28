"""Synthetic registry editions and PubMed notices, independent of downloads."""

import csv
import unittest
from datetime import date
from hashlib import sha256
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from evaluation.retraction_history import editions, evaluate, parse, replay
from evaluation.warning_replay import CONCERN, CORRECTION, panel, trial, warning_set
from evaluation.warning_sources import check, notice_pmids, pubmed_entries, timing

START, END, LAST = (date(year, 12, 31) for year in (2024, 2025, 2026))
HEADER = "Record ID,RetractionNature,RetractionDate,OriginalPaperDOI,OriginalPaperPubMedID,Subject,Journal,RetractionPubMedID,RetractionDOI\n"


def row(rid, name, when="12/31/2024", kind=CONCERN, pmid="", journal="J", notice=""):
    return (
        rid,
        kind,
        when,
        "10.9999/" + name,
        pmid,
        "(HSC)",
        journal,
        notice,
        f"10.9999/n{notice}",
    )


def retract(rid, name, when="01/01/2025", pmid=""):
    return row(rid, name, when, "Retraction", pmid)


def archive(day, *rows):
    stream = StringIO()
    stream.write(HEADER)
    csv.writer(stream).writerows(rows)
    stream.seek(0)
    return parse(day, stream)


class RetractionHistory(unittest.TestCase):
    def test_one_target_earliest_event_and_notice_types(self):
        records = archive(
            START,
            retract(1, "A", "12/31/2024"),
            (
                2,
                "Retraction",
                "02/29/2024",
                "https://doi.org/10.9999/a",
                "",
                "",
                "",
                "",
                "",
            ),
            row(3, "a", kind="Reinstatement"),
            row(4, "b", kind=CORRECTION),
            row(5, "c"),
            retract(6, "d"),
            (7, "Retraction", "01/01/2024", "Unavailable", "", "", "", "", ""),
        )
        self.assertEqual(records.earliest["10.9999/a"], date(2024, 2, 29))
        self.assertEqual(records.eligible(START), {"10.9999/a"})
        self.assertEqual(records.counts["missing_doi"], 1)
        self.assertEqual(warning_set(records, CORRECTION, START, 365), {"10.9999/b"})
        with self.assertRaises(ValueError):
            records.eligible(END)

    def test_backfill_vs_changed_fields(self):
        old = archive(
            START, retract(1, "old", "12/31/2024", "100"), retract(2, "future")
        )
        new = archive(
            END,
            retract(1, "renamed", "12/31/2024", "100"),
            retract(2, "future", "12/31/2024"),
            retract(3, "backfill", "01/01/2024"),
            retract(4, "other", "12/30/2024", "100"),
        )
        r = replay(old, new)
        self.assertEqual((r["archive_only"], r["both"], r["later_only"]), (1, 0, 4))
        self.assertEqual(r["later_only_with_existing_doi"], 1)
        self.assertEqual(
            r["absent_by_doi"],
            {"targets": 3, "health": 3, "without_id_or_pmid_match": 1},
        )
        self.assertEqual(
            (r["prior_record_id"], r["prior_retraction_pmid"], r["prior_both_keys"]),
            (1, 2, 1),
        )
        self.assertEqual(r["absent_365d"]["targets"], 1)
        self.assertEqual(evaluate([old, new])["consecutive"], [r])
        with self.assertRaises(ValueError):
            evaluate([new, old])

    def test_bad_input_and_archive_integrity(self):
        for bad in [
            [],
            [row(1, "a"), row(1, "b")],
            [row(1, "a", "02/30/2024")],
            [row(1, "a", kind="unknown")],
            [("one", "column")],
        ]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                archive(START, *bad)
        data = (HEADER + "1,Retraction,1/1/2024,10.9999/a,123,(HSC),J,,\n").encode()
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / f"{START}.csv"
            manifest = root / "manifest"
            source.write_bytes(data)
            manifest.write_text(
                f"{START} {START}T23:00:00+00:00 {'b' * 40} {sha256(data).hexdigest()} {len(data)}\n"
            )
            self.assertEqual(
                next(editions(root, manifest)).eligible(START), {"10.9999/a"}
            )
            source.write_bytes(data.replace(b"9999/a", b"9999/b"))
            with self.assertRaises(ValueError):
                list(editions(root, manifest))


class WarningReplay(unittest.TestCase):
    def test_rolling_window_in_leap_year(self):
        initial = archive(
            START,
            row(1, "a", "01/01/2024"),
            row(2, "b", "01/02/2024"),
            row(3, "c"),
            row(4, "d", "01/01/2025"),
            row(5, "e", kind=CORRECTION),
        )
        self.assertEqual(
            warning_set(initial, CONCERN, START, 365), {"10.9999/b", "10.9999/c"}
        )
        self.assertEqual(
            warning_set(initial, CONCERN, START, None),
            {"10.9999/a", "10.9999/b", "10.9999/c"},
        )
        for days in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                warning_set(initial, CONCERN, START, days)
        with self.assertRaises(ValueError):
            trial(initial, initial, initial)

    def test_each_predictor_against_each_outcome(self):
        # The four corners have four different hit counts.
        old = archive(START, row(1, "a"), row(2, "b"))
        horizon = archive(
            END,
            retract(3, "b"),
            retract(4, "a", "12/31/2024"),
            retract(5, "d", "01/01/2026"),
        )
        latest = archive(
            LAST,
            row(1, "a"),
            row(6, "c"),
            row(7, "d"),
            retract(3, "b"),
            retract(4, "a"),
            retract(5, "d", "12/31/2025"),
            retract(8, "c"),
        )
        matrix = trial(old, horizon, latest)["as_recorded"]
        for key, n, y0, y1 in [
            ("archive", 2, 1, 2),
            ("reconstructed", 3, 0, 3),
            ("shared", 1, 0, 1),
            ("lost", 1, 1, 1),
            ("gained", 2, 0, 2),
        ]:
            r = matrix[key]
            self.assertEqual((r["warnings"], r["horizon"], r["latest"]), (n, y0, y1))
            self.assertEqual(y1 - y0, r["outcome_added"] - r["outcome_lost"])
        self.assertEqual(len(panel([old, horizon, latest])), 4)
        with self.assertRaises(ValueError):
            panel([old, old])

    def test_eligibility_and_warning_identity(self):
        old = archive(
            START,
            row(1, "a"),
            row(2, "b"),
            retract(3, "a", "12/31/2024"),
            row(4, "x", pmid="77"),
        )
        horizon = archive(END, retract(5, "z"))
        latest = archive(
            LAST,
            row(1, "a"),
            row(2, "b"),
            retract(6, "b", "12/31/2024"),
            row(4, "renamed"),
            row(7, "alt", pmid="77"),
            row(8, "z"),
            retract(5, "z"),
        )
        r = trial(old, horizon, latest)
        self.assertEqual(r["as_recorded"]["gained"]["warnings"], 4)
        self.assertEqual(r["common_eligibility"]["gained"]["warnings"], 3)
        self.assertEqual(r["common_eligibility"]["lost"]["warnings"], 1)
        self.assertEqual(r["gained_same_record_or_pmid"]["warnings"], 3)
        self.assertEqual(r["gained_same_doi_any_date"]["warnings"], 1)
        self.assertEqual(r["gained_no_key_match"]["latest"], 1)


XML = """<PubmedArticleSet><PubmedArticle>
<MedlineCitation><PMID>31</PMID><CommentsCorrectionsList>
<CommentsCorrections RefType="ExpressionOfConcernFor"><PMID>21</PMID></CommentsCorrections>
<CommentsCorrections RefType="RetractionOf"><PMID>22</PMID></CommentsCorrections>
</CommentsCorrectionsList></MedlineCitation>
<PubmedData><History>
<PubMedPubDate PubStatus="entrez"><Year>2024</Year><Month>12</Month><Day>31</Day></PubMedPubDate>
<PubMedPubDate PubStatus="pubmed"><Year>2025</Year><Month>1</Month><Day>1</Day></PubMedPubDate>
</History><ArticleIdList><ArticleId IdType="doi">10.9999/N31</ArticleId></ArticleIdList></PubmedData>
</PubmedArticle></PubmedArticleSet>"""


class WarningSources(unittest.TestCase):
    def test_first_observed_on_sparse_grid_even_if_warning_disappears(self):
        initial = archive(START, row(1, "a"))
        horizon = archive(END, retract(2, "b"), retract(3, "a"))
        final = archive(
            LAST,
            row(1, "a"),
            row(4, "b"),
            row(5, "c"),
            retract(3, "a"),
            retract(2, "b"),
            retract(6, "c"),
            row(7, "d"),
            retract(8, "d", "01/01/2026"),
        )
        report = timing([initial, horizon, final])
        self.assertEqual(report["targets"], 3)
        self.assertEqual(
            [
                report[key]
                for key in ("warning_first", "retraction_first", "same_edition")
            ],
            [1, 1, 1],
        )
        self.assertEqual(
            report["observed_pairs"],
            [
                [str(START), str(END), 1],
                [str(LAST), str(END), 1],
                [str(LAST), str(LAST), 1],
            ],
        )
        with self.assertRaises(ValueError):
            timing([initial, final, horizon])

    def test_entry_and_notice_direction(self):
        self.assertEqual(
            pubmed_entries([StringIO(XML)]),
            {"31": ["2025-01-01", "10.9999/n31", ["21"]]},
        )
        for batch in [
            ["<ERROR/>"],
            ["<PubmedArticleSet><ERROR/></PubmedArticleSet>"],
            [XML, XML],
            [XML.replace('PubStatus="pubmed"', 'PubStatus="accepted"')],
        ]:
            with self.assertRaises(ValueError):
                pubmed_entries(map(StringIO, batch))

    def test_strict_match_requires_all_three_fields_on_one_notice(self):
        old = archive(START, row(1, "base"))
        latest = archive(
            LAST,
            row(1, "base"),
            row(2, "a", pmid="21", notice="31"),
            row(3, "a", pmid="21", notice="32"),
            row(4, "b", pmid="22", notice="33", journal="K"),
            row(5, "c", pmid="23", notice="34", journal="K"),
            retract(6, "b"),
        )
        entries = pubmed_entries([StringIO(XML)])
        entries.update(
            {
                "32": ["2024-01-03", "10.9999/wrong", ["21"]],
                "33": ["2024-12-31", "10.9999/n33", ["22"]],
                "34": ["2024-12-30", "10.9999/n34", ["999"]],
            }
        )
        r = check(old, latest, entries)
        self.assertEqual(notice_pmids(old, latest), ["31", "32", "33", "34"])
        self.assertEqual(r["added"]["dois"], 3)
        self.assertEqual(r["added"]["matching_notice_and_target"], 2)
        self.assertEqual(r["added"]["entry_by_cutoff"], 3)
        self.assertEqual(r["added"]["strict_by_cutoff"], 1)
        self.assertEqual(r["added_followed_by_retraction"]["strict_by_cutoff"], 1)
        self.assertEqual(r["drop_one_journal_added"], [[0, 1], [1, 2]])
        for bad in [{}, entries | {"99": entries["31"]}]:
            with self.assertRaises(ValueError):
                check(old, latest, bad)
