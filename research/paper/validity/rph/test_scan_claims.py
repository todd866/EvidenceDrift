from unittest import TestCase
from scipy.stats import fisher_exact
from scan_claims import exact, edge, residuals, Fraction, ET


class Claims(TestCase):
    def test_attainable(self):
        self.assertEqual(exact(34,155,1),{0:1,1:Fraction(34,189)})
        for k in range(1,6):
            for i,p in exact(34,155,k).items():
                self.assertAlmostEqual(float(p),fisher_exact([[i,34-i],[k-i,155-k+i]])[1])
        self.assertEqual([min(exact(34,155,k).values())<Fraction(1,200)
                          for k in range(1,5)],[False,False,False,True])

    def test_conflicting_margins(self):
        self.assertEqual(residuals([[2,32,34],[6,147,153],[8,181,189]]),
                         ((0,0,0),(0,-2,-2)))

    def test_edge(self):
        xml='<article><ref id="x">10.3390/ijerph192114311</ref><body><p>claim<xref rid="x"/></p></body></article>'
        self.assertEqual(len(edge(ET.fromstring(xml),'claim')),64)
        with self.assertRaises(ValueError):
            edge(ET.fromstring(xml.replace('rid="x"','rid="y"')),'claim')
