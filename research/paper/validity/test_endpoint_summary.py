import unittest
from endpoint_summary import evidence,lexical,summarize,tokens

class Endpoint(unittest.TestCase):
    def test_gate(self):
        def check(q,text,found=True):
            return evidence(dict(category='exact',quote=q,quote_found=found),text)
        self.assertEqual(check('0 deaths','No more than 0 deaths'),('exact',True,True))
        self.assertEqual(check('zero','zero deaths'),('exact',True,False))
        self.assertEqual(check('1 event','1 case',False),('exact',False,False))
        self.assertFalse(check('1 '*41,'1 '*41)[2])
        with self.assertRaises(AssertionError): check('2','1')
    def test_ranking(self):
        self.assertEqual(tokens('A 1 β 3.5 BMI bmi'),{'1','3','5','bmi'})
        p={'9':dict(title='pain',abstract='pain'),'10':dict(title='pain',abstract='score')}
        self.assertEqual(lexical('pain',p,p),'9')
        self.assertEqual(lexical('pain score',p,p),'10')
    def test_pool(self):
        pair={'4':('exact',True,False),'5':('partial',True,True)}
        x=summarize(pair,'5')
        self.assertEqual(x['random'],.5)
        self.assertEqual(x['review'],[set(),set(),{'4'}])
        self.assertTrue(x['exact'] and x['loose'] and not x['restricted'] and not x['lexical'])
        self.assertEqual(summarize({'5':pair['5']},'5')['review'][1],{'5'})
