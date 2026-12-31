import unittest

import reconstruction as r


class ReconstructionTests(unittest.TestCase):
    def test_christchurch_rates_force_different_denominators(self):
        result = r.christchurch_surgery_check()
        self.assertEqual(result["activation_denominators"], (267,))
        self.assertEqual(result["no_activation_denominators"], (160,))
        self.assertEqual(result["forced_total"], 427)
        self.assertNotEqual(result["forced_total"], result["reported_total"])
        self.assertEqual(result["recombined_total"], 193)

    def test_madigan_npv(self):
        result = r.madigan_old_npv_possible()
        self.assertFalse(result["compatible_with_zero_false_negatives"])
        self.assertFalse(result["compatible_with_one_false_negative"])
        self.assertEqual(result["true_negative_max"], 192)

    def test_madigan_simplified_tables(self):
        candidates = r.madigan_simplified_candidates()
        self.assertEqual(candidates, ((45, 32, 7, 160), (45, 33, 7, 159),
                                      (46, 33, 6, 159), (46, 34, 6, 158)))

    def test_norway_reversal(self):
        result = r.norway_ordering_reversal()
        self.assertTrue(result["reversal"])
        self.assertEqual(result["paralysis_severe"], r.Fraction(4, 5))
        self.assertEqual(result["penetrating_procedure"], r.Fraction(3, 5))

    def test_christchurch_alternatives(self):
        self.assertEqual([round(row[-1],2) for row in r.surgery()], [2.83,3.69,2.21])
        self.assertAlmostEqual(r.timing((90,32,12,29))[1],.006869529)
        self.assertAlmostEqual(r.timing((73,24,11,28))[1],.021848265)

    def test_opticc(self):
        cases=r.opticc()
        self.assertEqual(len(cases),28)
        self.assertEqual([(i,j) for i,j,rd,p in cases if p<.05],[(4,0),(5,0),(6,0),(6,1)])
        self.assertEqual((min(x[2] for x in cases),max(x[2] for x in cases)),(6.308,18.786))
        self.assertFalse(any(r.rounds_count(k,n,413) for n in range(1,70) for k in range(19)))
