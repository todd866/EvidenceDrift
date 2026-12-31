import unittest
from posted import table, inspect, number
from fisher import matches, count

class TestPosted(unittest.TestCase):
    def setUp(self):
        self.a={'groupIds':['A','B'],'ciNumSides':'TWO_SIDED','paramValue':'0','ciLowerLimit':'-1','ciUpperLimit':'1'}
        self.m={'groups':[{'id':x} for x in 'AB'],'analyses':[self.a],'type':'PRIMARY'}

    def test_missing_and_bad_ids(self):
        self.assertIsNone(number('NaN'))
        self.assertIsNone(number('NA'))
        self.assertEqual(len(table(self.m)[3]),1)
        self.a['groupIds']=['A','A']
        self.assertFalse(table(self.m)[1])
        self.a['groupIds']=['A','X']
        self.assertFalse(table(self.m)[1])

    def test_split(self):
        z=[{'groupId':x,'value':'0'} for x in 'AB']
        self.m['classes']=[{'categories':[{'measurements':[x]} for x in z]}]
        self.assertFalse(table(self.m)[0])
        self.m['classes']=[{'categories':[{'measurements':z}]}]
        self.assertTrue(table(self.m)[0])

    def test_outside(self):
        x={'resultsSection':{'outcomeMeasuresModule':{'outcomeMeasures':[{'type':'PRIMARY'},self.m]}}}
        self.a['ciLowerLimit']='2'
        r,iv,flags=inspect(x)
        self.assertEqual(len(flags),1)
        self.assertTrue(r['interval'])
        self.assertFalse(r['every'] or r['first'])
        self.a['ciNumSides']='ONE_SIDED'
        self.assertFalse(inspect(x)[0]['interval'])

    def test_counts(self):
        m={'paramType':'NUMBER','unitOfMeasure':'proportion of participants'}
        self.assertEqual(count(m,23,'0.43'),10)
        self.assertIsNone(count(m,400,'0.43'))
        self.assertFalse(matches(1,'.877'))
        self.assertTrue(matches(.876987,'.877'))
        self.assertTrue(matches(1e-8,'<0.0001'))
