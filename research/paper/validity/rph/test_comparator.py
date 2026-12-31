import unittest
from comparator import Study, eligible, pool


class TestComparator(unittest.TestCase):
    def test_published(self):
        studies = [Study(i,False,(),counts) for i,counts in enumerate(
            [(13,15,11,13),(32,151,36,106),(12,36,12,33)])]
        *stats,p = pool(studies)
        self.assertEqual([round(x,2) for x in stats],[.84,.56,1.25,5.17,.08])
        self.assertEqual([round(x*100,1) for x in p],[42,35.3,22.7])
        self.assertLess(pool(studies[1:])[2],1)
        self.assertGreater(pool(studies[2:])[2],1)

    def test_selection(self):
        a,b,c = [Study(i,r,p,(1,2,1,2)) for i,(r,p) in
                 enumerate([(True,('AB','A')),(False,('A','C')),(True,('A','C'))])]
        self.assertEqual(eligible([a,b,c],('A','C')),[b,c])
        self.assertEqual(eligible([a,b,c],('A','C'),True),[c])
        self.assertEqual(eligible([a,b,c],('C','A')),[])
        for group in ([],[Study(1,False,(),(0,2,1,2))],[Study(1,True,(),(2,2,2,2))]):
            with self.assertRaises(ValueError):
                pool(group)
