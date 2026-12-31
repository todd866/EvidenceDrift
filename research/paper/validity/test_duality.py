import unittest
from duality import classify,probability

class Printed(unittest.TestCase):
    def test_tail(self):
        for p in ('<0.05','≤0.01','0.049','=4e-2'):self.assertEqual(probability(p),'yes')
        for p in ('>0.05','≥0.05','0.051'):self.assertEqual(probability(p),'no')
        for p in ('<=0.05','>0.01','<0.06','1.5','<0','NaN'):self.assertEqual(probability(p),'unresolved')
        self.assertEqual(probability('0.050'),'boundary')

    def test_null(self):
        a=dict(ciPctValue='95',pValue='0.1',ciLowerLimit='0.6',ciUpperLimit='1.2')
        self.assertEqual(classify(dict(a,paramType='Stratified Cox proportional hazards')),'CI_no_p_no')
        self.assertEqual(classify(dict(a,paramType='Odds Ratio (OR)')),'CI_no_p_no')
        self.assertEqual(classify(dict(a,paramType='Mean Difference')),'CI_yes_p_no')
        self.assertEqual(classify(dict(a,paramType='Mean Difference',ciLowerLimit='0')),'boundary')
        self.assertEqual(classify(dict(a,paramType='Mean')),'scale')
