import unittest
from dataclasses import replace
from datetime import date

from evaluation.pubmed_pairs import Article, cohort

START = date(2024, 1, 2)
END = date(2024, 12, 31)
FOLLOW = date(2025, 1, 1)
EARLY = date(2023, 1, 1)


def paper(pmid, **changes):
    row = Article(pmid, EARLY, EARLY, "J", 2023, frozenset({"Journal Article"}))
    return replace(row, **changes)


def notice(pmid, when, *targets, retract=False):
    kind = "Retraction Notice" if retract else "Expression of Concern"
    relation = "RetractionOf" if retract else "ExpressionOfConcernFor"
    return paper(
        pmid,
        created=when,
        entered=when,
        types=frozenset({kind}),
        links=frozenset((relation, p) for p in targets),
    )


def index(*records):
    return {r.pmid: r for r in records}


class PubMedPairs(unittest.TestCase):
    def test_future_retraction_is_an_outcome_even_for_a_control(self):
        rows = index(
            paper(100),
            paper(101),
            paper(
                99,
                types=frozenset({"Journal Article", "Retracted Publication"}),
                links=frozenset({("RetractionIn", 902)}),
            ),
            notice(901, START, 100),
            notice(902, FOLLOW, 99, retract=True),
        )
        result = cohort(rows, 2024)
        self.assertEqual(result.pairs, {100: 99})
        self.assertEqual(result.events, {99})
        self.assertEqual(cohort(dict(reversed(rows.items())), 2024).pairs, result.pairs)

    def test_multiple_targets_repeated_notices_and_no_control_reuse(self):
        rows = index(
            paper(102),
            paper(103),
            paper(101),
            paper(100),
            notice(900, START, 102, 100),
            notice(901, END, 100),
            notice(902, date(2025, 12, 31), 100, 102, retract=True),
            notice(903, date(2026, 1, 1), 101, retract=True),
        )
        result = cohort(rows, 2024)
        self.assertEqual(result.targets, {100, 102})
        self.assertEqual(result.pairs, {100: 101, 102: 103})
        self.assertEqual(result.events, {100, 102})

    def test_window_is_clock_specific_and_includes_january_first_in_2023(self):
        rows = index(
            paper(100),
            paper(110),
            paper(120),
            notice(900, EARLY, 100),
            notice(901, date(2024, 1, 1), 110),
            replace(notice(902, FOLLOW, 120), entered=END),
        )
        self.assertEqual(cohort(rows, 2023).targets, {100})
        self.assertEqual(cohort(rows, 2024).targets, set())
        self.assertEqual(cohort(rows, 2024, clock="entered").targets, {120})

    def test_prior_and_unresolved_retractions_missing_and_late_originals(self):
        rows = index(
            paper(100),
            paper(101),
            paper(102, links=frozenset({("RetractionIn", 999)})),
            paper(103, created=FOLLOW),
            paper(104),
            notice(900, START, 100, 101, 102, 103, 104, 105),
            notice(901, EARLY, 100, retract=True),
            notice(902, END, 101, retract=True),
        )
        result = cohort(rows, 2024)
        self.assertEqual(result.targets, {104})
        self.assertIn(102, result.uncertain)

    def test_matching_requires_eligible_neighbors_within_four(self):
        rows = index(
            paper(100),
            paper(99),
            paper(101),
            paper(98, journal="K"),
            paper(102, year=2022),
            paper(97, types=frozenset({"Journal Article", "Editorial"})),
            paper(103, created=FOLLOW),
            paper(96, types=frozenset({"Journal Article", "Published Erratum"})),
            paper(104),
            paper(105),
            notice(900, START, 100),
            notice(901, EARLY, 99),
            notice(902, END, 101, retract=True),
        )
        self.assertEqual(cohort(rows, 2024).pairs, {100: 104})
        self.assertEqual(
            cohort({k: v for k, v in rows.items() if k != 104}, 2024).pairs, {}
        )

    def test_reverse_or_untyped_concern_alone_is_insufficient(self):
        rows = index(
            paper(100, links=frozenset({("ExpressionOfConcernIn", 900)})),
            paper(101),
            replace(notice(900, START, 101), types=frozenset({"Editorial"})),
        )
        self.assertEqual(cohort(rows, 2024).targets, set())
