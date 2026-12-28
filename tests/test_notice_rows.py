import unittest
from xml.etree import ElementTree as ET

from evaluation.notice_rows import scan, timeline


class NoticeRows(unittest.TestCase):
    def test_bibliography_caption_and_row_are_separate(self):
        xml = ET.fromstring("""<article><front><article-meta><pub-date pub-type="epub"><day>2</day><month>10</month><year>2024</year></pub-date><pub-date pub-type="ppub"><year>2025</year></pub-date></article-meta></front>
          <body><table-wrap id="A"><caption><xref rid="p q"/></caption>
          <table><tr><td>Excluded <xref rid="z p"/></td></tr></table></table-wrap></body>
          <back><ref-list>
          <ref id="p">RETRACTED <pub-id pub-id-type="doi">10.1234/XYZ</pub-id></ref>
          <ref id="q"><pub-id pub-id-type="pmid">3</pub-id></ref>
          <ref id="r"><pub-id pub-id-type="doi">10.1234/b</pub-id></ref>
          <ref id="s"><pub-id pub-id-type="doi">10.1234/b</pub-id><pub-id pub-id-type="pmid">4</pub-id></ref>
          </ref-list></back></article>""")
        hits = scan(xml, {2, 3}, {"10.1234/b"}, {"10.1234/xyz": {2}, "10.1234/b": {3}})
        self.assertEqual(timeline(xml), {"epub": "2024-10-02"})
        self.assertEqual(
            hits["p"],
            {"source": "archive", "tables": ["A"], "rows": [["A", 1]], "marked": True},
        )
        self.assertEqual(hits["q"]["tables"], ["A"])
        self.assertFalse(hits["q"]["rows"])
        self.assertEqual(hits["r"]["source"], "both")
        self.assertFalse(hits["r"]["tables"])
        self.assertEqual(hits["s"]["source"], "conflict")
