from itertools import permutations,product
from unittest import TestCase
import numpy as np
from resolution import plugin,exact_noise,learn,evaluate,crossfit,shuffled_codes,positive


class Resolution(TestCase):
    def setUp(self):
        self.a=np.repeat([0,1],4)
        self.z=np.tile([0,0,1,1],2)
        self.y=self.a^self.z

    def test_exact(self):
        a,y,z=self.a,self.y,self.z
        brute=[plugin(a,y,np.array(x+w))[0] for x,w in
               product(permutations(z[:4]),permutations(z[4:]))]
        self.assertAlmostEqual(exact_noise(a,y,z),np.mean(brute))
        for row in shuffled_codes(a,z,20,161):
            for g in (0,1):
                self.assertEqual(sorted(row[a==g]),sorted(z[a==g]))

    def test_known_direction(self):
        a,y,z=self.a,self.y,self.z
        rule=learn(a,y,z)
        self.assertEqual(plugin(a,y,z)[0],1)
        self.assertEqual(evaluate(a,y,z,rule),1)
        self.assertEqual(evaluate(a,1-y,z,rule),-1)
        self.assertEqual(plugin(a,y,z*0)[0],0)
        self.assertEqual(plugin(a,y,a),(0.,1.,0))

    def test_holdout(self):
        a,y,z=self.a,self.y,self.z
        self.assertEqual(list(crossfit(a,y,z,8,162)),list(crossfit(a,y,z,8,162)))
        data=np.tile(np.stack((a,y,y,z),axis=1),(30,1))
        self.assertEqual(positive(data),(.5,1.,1.))
