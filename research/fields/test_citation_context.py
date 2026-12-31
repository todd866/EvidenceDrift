import unittest
from citation_context import locate

REF = '<ref id="r"><surname>Yilmaz</surname><year>2024</year><pub-id pub-id-type="pmid">7</pub-id></ref>'


def hits(body, extra=""):
    xml = f'<article xmlns="urn:test"><body><p>{body}</p></body><back>{REF}{extra}</back></article>'
    return [k for _, k, _ in locate(xml, 7)]


class TestContexts(unittest.TestCase):
    def test_unlinked(self):
        self.assertEqual(hits('Yılmaz <italic>et al</italic>., 2024'), ['candidate'])
        self.assertEqual(hits('Yilmaz (2023) or Ayilmaz 2024 or Yilmaz 2024b'), [])

    def test_collision(self):
        second = '<ref id="s"><surname>Yılmaz</surname><year>2024</year></ref>'
        self.assertEqual(hits('Yilmaz (2024)', second), ['ambiguous'])
        self.assertEqual(hits('<xref ref-type="bibr" rid="s r">2024</xref>', second), ['linked'])
        with self.assertRaises(ValueError):
            hits('Yilmaz (2024)', REF)


if __name__ == '__main__':
    unittest.main()
