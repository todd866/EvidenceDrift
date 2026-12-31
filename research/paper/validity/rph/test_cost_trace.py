import unittest
from cost_trace import inspect, ET, TARGET


class Trace(unittest.TestCase):
    def test_link(self):
        doc = ET.fromstring(f'<article><body><p>$2,109 to $18 592 <xref rid="a b"/></p></body><back><ref id="b">{TARGET}</ref></back></article>')
        self.assertEqual(inspect(doc),('body',1,1,0,1,1,1))

    def test_other_context(self):
        doc = ET.fromstring(f'<article><body><p>18593</p><p><xref rid="a"/></p></body><back><ref id="a">{TARGET}</ref></back></article>')
        self.assertEqual(inspect(doc),('body',1,1,0,1,0,0))

    def test_ignore_reference_and_longer_number(self):
        doc = ET.fromstring('<article><body><p>918592</p></body><back>18,592</back></article>')
        self.assertEqual(inspect(doc),('body',0,0,0,0,0,0))

    def test_implicit_range_requires_unique_labels(self):
        xml = f'''<article><body><p><xref ref-type="bibr" rid="a">1</xref>–
        <xref ref-type="bibr" rid="c">3</xref></p></body><back>
        <ref id="a"><label>1.</label></ref><ref id="b"><label>2.</label>{TARGET}</ref>
        <ref id="c"><label>3.</label></ref></back></article>'''
        self.assertEqual(inspect(ET.fromstring(xml))[2:4],(0,1))
        ambiguous = xml.replace('</back>','<ref id="d"><label>2</label></ref></back>')
        self.assertEqual(inspect(ET.fromstring(ambiguous))[2:4],(0,0))

    def test_frozen_counts(self):
        from pathlib import Path
        import csv
        with Path(__file__).with_name('cost_trace.csv').open() as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len({r['work'] for r in rows}),377)
        self.assertEqual(sum(r['status']=='body' for r in rows),149)
        self.assertEqual(sum(r['range_only']=='1' for r in rows),5)
        self.assertEqual([r['pmc'] for r in rows if r['linked_range']=='1'],['13227840'])
        self.assertEqual([r['status'] for r in rows if r['pmc']=='10894784'],['no_xml'])
