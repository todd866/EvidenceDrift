import unittest
import numpy as np
from nileflow import sample,setup,draw,block,model


class Sharing(unittest.TestCase):
    def test_population_order(self):
        for pulse in [None,'source','other']:
            g=next(draw(1,1111,pulse=pulse))
            self.assertEqual(g.shape[1],650)
            self.assertEqual(model(pulse=pulse).debug().epochs[1].populations[6].start_size,2000)

    def test_filters(self):
        g=np.zeros((3,650),dtype=int)
        for i,k in enumerate([20,60,120]):
            g[i,250:250+k]=1
        self.assertIsNotNone(block(g))
        self.assertIsNone(block(g,True))
        self.assertIsNotNone(block(g[[0,0,0]],True))

    def test_swap_and_tail(self):
        g=np.zeros((2,650),dtype='u1')
        g[:,0]=1
        g[:,50]=2
        g[:,100]=3
        g[0,250:270]=1
        g[1,250:271]=2
        d=setup(g)
        a,b=sample(d,True),sample(d,False)
        np.testing.assert_array_equal(a,[4,25,1,1,1,50,50,0,50])
        np.testing.assert_array_equal(a,b[[0,1,3,2,4,6,5,8,7]])
