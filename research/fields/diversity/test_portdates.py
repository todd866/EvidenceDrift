from unittest import TestCase
from itertools import product
from portdates import gap,malder,extract

class Dates(TestCase):
    def test_extremes(self):
        for d,k in [((24,20,27),(33,29,37)),((32,28,38),(14,9,17))]:
            x,l,h=gap(d,k)
            all_gaps=[b-a for a,b in product(d[1:],k[1:])]
            self.assertEqual((x,l,h),(k[0]-d[0],min(all_gaps),max(all_gaps)))
    def test_amplitudes_and_failure(self):
        r=malder('Zgent1 Bajo Derawan X Y 7.16e-05 +/- 1.34e-05 5.33 26.61 +/- 5.76 4.62 Bajo Kotabaru A B failed*')
        self.assertEqual(r,{'Derawan':[(('26.61','5.76'),)],'Kotabaru':[()]})
    def test_panels(self):
        tags=['B-DRW','B-KTBR','B-KDR']
        s=' '.join(t+' null0 Uncertain 9 (8-10) null1 Multiple- dates 7 (6-8) 2 (1-3)' for t in tags+[a+'*' for a in tags]+['Bugis'])
        self.assertEqual(len(extract(s)['B-KDR*',1][1]),2)
        with self.assertRaises(AssertionError):
            extract(s.replace(' 2 (1-3)',''))
