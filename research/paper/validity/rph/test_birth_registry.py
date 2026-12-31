import unittest
from birth_registry import tag,integer,posted,score


class BirthRegistry(unittest.TestCase):
    def test_tags(self):
        for name in ('Biochemical Pregnancy','Miscarriage per Clinical Pregnancy',
                     'Preterm Delivery Among Live Birth','Ongoing Pregnancy'):
            self.assertEqual(tag(name),'')
        self.assertEqual(tag('Cumulative live-birth rate'),'L')
        self.assertEqual(tag('Clinical Pregnancies'),'C')

    def test_rounding(self):
        self.assertEqual(integer('33.3',135,True),45)
        self.assertIsNone(integer('37.1',135,True))
        self.assertIsNone(integer('50',500,True))
        self.assertIsNone(integer('40',39,False))

    def test_nonreport(self):
        self.assertFalse(posted({'title':'Live Birth'}))
        self.assertTrue(posted({'classes':[{'categories':[{'measurements':[{'value':'0'}]}]}]}))

    def test_orientation(self):
        arms=[(11,44),(26,52)]
        self.assertEqual(score(arms)[:2],score(arms[::-1])[:2])
        self.assertAlmostEqual(score(arms)[2],score(arms[::-1])[2])
        self.assertEqual(score(arms)[1],25)
