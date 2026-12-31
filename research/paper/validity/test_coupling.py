import unittest
from coupling import path,radius,person_years
from return_probe import build,tasks,valid
class Coupling(unittest.TestCase):
    def test_boundary(self):
        for i in range(1,11):
            for j in range(11):
                for k in range(11):
                    for d in [.01,.5,1.]:
                        rho=radius(i/10,j/10,k/10,d)
                        if j*k==10*i:self.assertAlmostEqual(rho,1)
                        else:self.assertEqual(rho>1,j*k>10*i)
    def test_neutral(self):
        self.assertAlmostEqual(path(.2,0,1,.9)[0],.8**20)
        self.assertAlmostEqual(path(.2,.4,0,.9)[0],.8**20)
        self.assertGreater(person_years(.0003,1.5),person_years(.0003,2))
    def test_challenge(self):
        jobs=list(tasks())
        self.assertEqual(len(set(j[0] for j in jobs)),24)
        for _,_,style,mode,ids in jobs:
            self.assertEqual(len(set(ids)),6)
            self.assertEqual(sum(i%3==0 for i in ids),2)
            for i in ids:
                (bins,names,history,audit),truth,wrong=build(i,style,mode)
                self.assertEqual(audit,'Audit register: '+bins[truth])
                self.assertTrue(history[0].endswith(names[truth^int(wrong)]+'.'))
        self.assertFalse(valid([[j+1,0,False] for j in range(6)]))
