import gzip
import io
import unittest
from datetime import date
from xml.etree import ElementTree as ET

from evaluation.pm_archive import filter_comments
from evaluation.pubmed_pairs import article, frozen, paired, replay


class PubMedArchive(unittest.TestCase):
    def test_reverse_links_cannot_become_events(self):
        early = frozen(
            [
                (1, "ExpressionOfConcernFor", 10),
                (1, "ExpressionOfConcernFor", 10),
                (2, "ExpressionOfConcernFor", 12),
                (3, "RetractionOf", 12),
                (13, "ExpressionOfConcernIn", 4),
            ]
        )
        late = frozen(
            [
                (3, "RetractionOf", 12),
                (4, "RetractionOf", 10),
                (5, "RetractionOf", 13),
                (14, "RetractionIn", 6),
            ]
        )
        self.assertEqual(
            replay(early, late),
            {
                "warned": 1,
                "followed_by_retraction": 1,
                "new_retractions": 2,
                "warnings_lost": 1,
                "retractions_lost": 0,
            },
        )

    def test_extract_versions_and_null_links(self):
        output = io.BytesIO()
        result = filter_comments(
            gzip.compress(b"1\t2\tRetractionOf\t3\n2\t1\tRetractionIn\t\\N\n\\.\n"),
            output,
        )
        self.assertEqual(result["unresolved"], {"RetractionIn": 1})
        self.assertEqual(output.getvalue().splitlines()[1:], [b"1\tRetractionOf\t3"])
        with self.assertRaises(ValueError):
            filter_comments(gzip.compress(b"1\tRetractionOf\t3\n"), io.BytesIO())
        with self.assertRaises(EOFError):
            filter_comments(
                gzip.compress(b"1\tRetractionOf\t3\n\\.\n")[:-2], io.BytesIO()
            )

    def test_xml_clock_and_ambiguous_identifier(self):
        xml = ET.fromstring("""<PubmedArticle><MedlineCitation><PMID>1</PMID>
          <Article><Journal><JournalIssue><PubDate><MedlineDate>2021 Dec-2022 Jan</MedlineDate></PubDate></JournalIssue></Journal>
          <PublicationTypeList><PublicationType UI="D016440">Retraction of Publication</PublicationType></PublicationTypeList></Article>
          <CommentsCorrectionsList><CommentsCorrections RefType="RetractionOf"><PMID>11</PMID></CommentsCorrections></CommentsCorrectionsList></MedlineCitation>
          <PubmedData><History>
          <PubMedPubDate PubStatus="pubmed"><Year>2021</Year><Month>12</Month><Day>3</Day></PubMedPubDate>
          <PubMedPubDate PubStatus="entrez"><Year>2024</Year><Month>1</Month><Day>3</Day></PubMedPubDate>
          </History><ArticleIdList><ArticleId IdType="doi">10.1234/a</ArticleId>
          <ArticleId IdType="doi">10.1234/b</ArticleId></ArticleIdList></PubmedData></PubmedArticle>""")
        row = article(xml)
        self.assertEqual(
            (row.created, row.entered, row.year, row.doi),
            (date(2024, 1, 3), date(2021, 12, 3), 2021, None),
        )
        self.assertEqual(row.links, {("RetractionOf", 11)})
        self.assertEqual(row.types, {"Retraction Notice"})
        with self.assertRaises(ValueError):
            paired({}, {1: 3, 2: 3}, set())
