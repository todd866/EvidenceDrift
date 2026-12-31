import unittest
from outside import records,aggregate


class Coverage(unittest.TestCase):
    def test_missing_and_duplicate(self):
        x="""<PubmedArticle><MedlineCitation><PMID>1</PMID>
        <MedlineJournalInfo><MedlineTA>J</MedlineTA></MedlineJournalInfo>
        <Article><GrantList><Grant/></GrantList><Abstract><AbstractText>test</AbstractText>
        </Abstract></Article><OtherAbstract Type="plain-language-summary" Language="fre">
        <AbstractText>French</AbstractText></OtherAbstract></MedlineCitation></PubmedArticle>"""
        self.assertEqual(records('<s>'+x+'</s>',['1']),{'1':['J',1,[]]})
        z=records('<s>'+x.replace('fre','eng')+'</s>',['1'])
        self.assertEqual(z['1'][2],['test','French'])
        for xml in ('<s/>','<s>'+x+x+'</s>'):
            with self.assertRaises(ValueError):
                records(xml,['1'])

    def test_coverage(self):
        d={'1':['J',0,[]],'2':['J',0,['abc','xyz']],'3':['K',1,[]]}
        a=aggregate(d)
        self.assertEqual(a['coverage'],[['J',0,0,1],['J',0,1,1],['K',1,0,1]])
        self.assertEqual(list(a['pairs']),['2'])
        self.assertNotIn('xyz',str(a))


class Completion(unittest.TestCase):
    def test_exact_range(self):
        from bleeding import limits
        from fractions import Fraction as F
        for n in range(3,10):
            for m in range(2,10):
                all_diffs=[F(1+j,m)-F(2+i,n) for i in range(n-3+1)
                           for j in range(m-2+1)]
                self.assertEqual(limits((2,3,n),(1,2,m)),(min(all_diffs),max(all_diffs)))
        with self.assertRaises(ValueError):
            limits((4,3,5),(1,2,5))
