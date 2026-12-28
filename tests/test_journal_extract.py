import unittest

from evaluation.journal_extract import aggregate, mark_links, mark_types
from evaluation.journal_history import Journal, evaluate


class JournalExtract(unittest.TestCase):
    def test_article_year_and_link_direction(self):
        flags = bytearray(20)
        mark_types(
            flags,
            [(str(i).encode(), b"Journal Article", b"D016428") for i in range(1, 10)]
            + [
                (b"9", b"Editorial", b"D016421"),
                (b"4", b"Retracted Publication", b"D016441"),
            ],
        )
        early = ({}, {1: {22}})
        first = ({6: {29}}, {1: {22}, 2: {23}})
        last = ({4: {31}}, {1: {22}, 2: {23}, 4: {28}, 5: {27}, 7: {27}})
        mark_links(flags, first, early, last, {3})

        def row(i, y):
            return [str(i).encode(), b"Journal", b"J", None, str(y).encode()]

        groups, counts = aggregate(
            flags, [row(i, 2023 if i < 3 else 2024) for i in range(1, 10)]
        )
        self.assertEqual(groups[b"Journal", b"J"], [2, 1, 4, 3, 1])
        self.assertEqual(counts["prior_notice"], 2)
        self.assertEqual(counts["ineligible_type"], 1)
        with self.assertRaises(ValueError):
            aggregate(flags, [row(8, 2024)])

    def test_duplicate_strata_and_title_key(self):
        a = Journal("A", "J", 500, 1, 5, 3, 1)
        b = Journal("A", "K", 400, 2, 5, 1, 1)
        c = Journal("B", "B", 500, 0, 20, 0, 0)
        with self.assertRaises(ValueError):
            evaluate([a, a, c])
        r = evaluate([a, b, c])
        self.assertEqual(r["eligible"]["events"], 3)
        self.assertEqual(r["title_only"]["groups"]["exposed"]["events"], 4)
        self.assertEqual(r["single_target_only"]["groups"]["exposed"]["events"], 1)
        self.assertEqual(
            r["without_largest_event_journal"]["groups"]["exposed"]["papers"], 0
        )
