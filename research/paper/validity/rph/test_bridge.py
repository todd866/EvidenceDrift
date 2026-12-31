from unittest import TestCase
from xml.etree.ElementTree import fromstring
from bridge import SJ,LIVE,MATCH,grid,data,fit,wide,tally
from compete_trace import FRAME,paragraphs


class Bridge(TestCase):
    def test_match(self):
        self.assertEqual([i for i,j in enumerate(MATCH) if LIVE[i]!=SJ[j]],[3])
        self.assertEqual(sorted(data(1,1,1)),sorted(SJ))
        self.assertEqual(sum(n+m for _,n,_,m in SJ),9226)

    def test_anchors(self):
        g=grid()
        self.assertEqual(tuple(round(x,2) for x in g[(0,)*6]),(1.15,.90,1.47))
        self.assertEqual(tuple(round(x,2) for x in g[(1,)*6]),(1.11,1.,1.23))
        self.assertTrue(all((lo>1)==bool(bits[2]) for bits,(_,lo,_) in g.items()))
        self.assertEqual([i for i in range(9) if fit(SJ[:i]+SJ[i+1:],1,1,1)[1]>1],[0,5,8])

    def test_pair(self):
        full,minus=wide(),wide(5)
        self.assertEqual(tally(full),{(False,True):254,(False,False):2})
        self.assertEqual(tally(minus),{(False,True):65,(False,False):191})
        self.assertEqual([r[:2] for r in full],[r[:2] for r in minus])
        self.assertEqual(sum(x[3][1]<=1 and y[3][1]<=1 for x,y in zip(full,minus)),2)

    def test_refs(self):
        self.assertEqual(len(set(FRAME)),21)
        root=fromstring('<article><body><p><xref rid="b a"/></p></body><ref id="a">'
                        '40561125</ref><ref id="b">405611250</ref></article>')
        self.assertEqual(paragraphs(root),(1,1))
