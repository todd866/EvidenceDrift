import unittest
from count_reuse import origins, summarize


class Counts(unittest.TestCase):
    def test_diamond(self):
        g = {'a':[], 'b':['a'], 'c':['a'], 'd':['b','c','e'], 'e':[]}
        self.assertEqual(origins(g,'d'),{'a','e'})
        for bad in ({'a':['b']},{'a':['b'],'b':['a']}):
            with self.assertRaises(ValueError):
                origins(bad,'a')

    def test_unread_is_unknown(self):
        a = dict(openalex='a',review_state='passage',count_role='treated')
        b = dict(openalex='b',review_state='bibliography',count_role='unknown')
        self.assertEqual(summarize('ab',[a,b],'s'),(1,1,2,1))
        for rows in ([a],[a,b,b],[a,dict(b,count_role='other')]):
            with self.assertRaises(ValueError):
                summarize('ab',rows,'s')
