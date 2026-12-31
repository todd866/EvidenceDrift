import unittest
from xml.etree import ElementTree as ET
from hta import extract,verify,digest,possible


class Audit(unittest.TestCase):
    def test_mixed_markup(self):
        root=ET.fromstring("""<PubmedArticleSet><PubmedArticle><MedlineCitation>
        <PMID>2</PMID><Article><Abstract><AbstractText>a <i>word</i> here</AbstractText>
        </Abstract></Article><OtherAbstract Type="plain-language-summary" Language="eng">
        <AbstractText>lay</AbstractText></OtherAbstract></MedlineCitation>
        </PubmedArticle></PubmedArticleSet>""")
        self.assertEqual(dict(extract(root)),{'2':('a word here','lay')})

    def test_lock(self):
        d={'2':('source','summary')}
        row=('2','met','P','0','0',digest(d['2']),'why')
        self.assertEqual(verify([row],d)[('met','P')],1)
        for rows in ([],[row,row]):
            with self.assertRaises(ValueError):
                verify(rows,d)
        with self.assertRaises(ValueError):
            verify([row],{'2':('changed','summary')})

    def test_rounding(self):
        self.assertEqual(possible(53,177),[])
        self.assertEqual(possible(53,170),[9])
        self.assertEqual(possible(60,133),[8])
        self.assertEqual(possible(16,63),[1])
