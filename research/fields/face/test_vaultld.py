from unittest import TestCase
from vaultld import parse,bounds,pairs
from phasecheck import ld

class Link(TestCase):
    def test_inheritance(self):
        self.assertEqual(ld(b'0011',b'1100'),1)
        self.assertEqual(ld(b'0011',b'0101'),0)
        self.assertAlmostEqual(ld(b'0001',b'0011'),1/3)
        self.assertIsNone(ld(b'0011',b'0000'))
    def test_panel(self):
        def row(group):
            return dict(population_name=group,r2='0.8',variation1='x',variation2='y')
        target=row('1000GENOMES:phase_3:GBR')
        self.assertEqual(bounds(parse([row('other'),target],'y','x')),(1,26))
        with self.assertRaises(AssertionError):
            parse([target,target],'x','y')
    def test_window(self):
        self.assertEqual(pairs([('1',3,'a'),('1',2,'b'),('2',3,'c')],
                               [('1',500003,'d')]),[('d','a',500000)])
