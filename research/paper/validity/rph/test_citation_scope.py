import unittest
from citation_scope import contexts, records, ET


class Citation(unittest.TestCase):
    def test_multiple_ids_and_nested_table(self):
        doc = ET.fromstring('<article><body><p><xref rid="z a">2</xref></p>'
            '<tr><td>proxy</td><td><p><xref rid="a">2</xref></p></td></tr>'
            '</body><back><ref id="a">Target title</ref></back></article>')
        self.assertEqual(contexts(doc,'doi','target title'),({'a'},['2','proxy2']))

    def test_reference_is_not_context(self):
        doc = ET.fromstring('<article><body/><back><ref id="a">10.1002/hec.3900</ref></back></article>')
        self.assertEqual(contexts(doc),({'a'},[]))

    def test_unique_cohort(self):
        self.assertEqual(len({r['doi'] for r in records()}),len(records()))
