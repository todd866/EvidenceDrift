import unittest
import oral


class Oral(unittest.TestCase):
    def test_symmetry(self):
        m=set(oral.compatible('R',oral.ROWS[5]['R']))
        self.assertIn((17,60,16,60),m)
        self.assertIn((44,60,43,60),m)

    def test_constant(self):
        _,w,p,h,i=oral.pool([(2,10,2,10)]*2)
        self.assertEqual((w,p,h,i),((50,50),1,1,0))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            oral.pool([])

    def test_nesting(self):
        self.assertEqual(list(oral.joint('O')),
            [((21,67,19,67),(4,67,3,67),(52,67,49,67)),
             ((48,67,46,67),(4,67,3,67),(52,67,49,67))])
        self.assertEqual(list(oral.joint('Z')),
            [((9,100,18,100),(5,100,4,100),(80,100,91,100))])

    def test_figures(self):
        for fig,rows in oral.ROWS.items():
            summaries={oral.pool(x) for x in oral.product(
                *(oral.compatible(k,t) for k,t in rows.items()))}
            self.assertEqual(len(summaries),1)
            self.assertEqual(summaries.pop()[0],
                {2:(.9,.59,1.35),3:(1.41,.63,3.13),
                 4:(.94,.62,1.42),5:(1.08,.67,1.75)}[fig])
