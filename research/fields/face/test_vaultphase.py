import unittest
from vaultphase import bits, dose, moments


class Phase(unittest.TestCase):
    def test_flip(self):
        self.assertEqual(bits(b'0110',('G','A'),'A'),bits(b'1001',('A','G'),'A'))
        with self.assertRaises(AssertionError):
            bits(b'01',('G','A'),'T')

    def test_opposite_phase_equal_counts(self):
        self.assertEqual(dose([0,1]),dose([1,0]))

    def test_panel_means(self):
        self.assertEqual(moments([0,0],[1,1]),(0,0,0))
        self.assertEqual(moments([0,1,2],[2,1,0]),(2,2,-2))
        self.assertEqual(moments([0,1,2],[0,2,0])[2],0)
