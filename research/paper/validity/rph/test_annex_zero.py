import unittest
from annex_zero import screen
from ivf_horizon import audit


class Check(unittest.TestCase):
    def test_split(self):
        text='19 per 1,000   0 per 1,000   not\n               (0 to 0)      estimable'
        self.assertEqual(list(screen(text)),[[1,1,1,2,1,2,'quarantine',None]])
        self.assertEqual(list(screen('0 per 1,000   1.0 (0.1 to 2)')),[])
        for bad in [text.replace('not',''),text.replace('   0 per','   10 per'),
                    text.replace('(0 to 0)',''),text+'\nestimable',text.replace('\n','\f')]:
            with self.assertRaises(ValueError):
                list(screen(bad))

    def test_horizon(self):
        _,old,_,_,new,_=audit()
        self.assertEqual((old[2],new[2]),(2037,2039))
        self.assertAlmostEqual(float(old[6]),.95990,5)
        self.assertAlmostEqual(float(new[6]),.96579,5)
        self.assertGreater(float(new[3])-float(old[3]),.30)
        self.assertGreater(float(new[4])-float(old[4]),.30)


class Direction(unittest.TestCase):
    def test_swap(self):
        from effect_direction import review,annex,Contrast
        from dataclasses import replace
        self.assertEqual(review.check(annex),'unchanged_odds_under_reversed_arms')
        self.assertEqual(review.check(review),'compatible')
        self.assertEqual(review.check(replace(annex,odds=(1.64,1.39,1.96))),'compatible')
        with self.assertRaises(ValueError):
            review.check(replace(annex,event='severe OHSS'))
        with self.assertRaises(ValueError):
            review.check(replace(annex,intervention='short agonist'))
        with self.assertRaises(ValueError):
            Contrast('OHSS','a','b',(0,0,0))
