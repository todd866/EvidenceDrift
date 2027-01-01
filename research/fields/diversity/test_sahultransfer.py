from itertools import product
import numpy as np
import unittest
from sahultransfer import routes,coast_distance


class Routes(unittest.TestCase):
    def test_corner(self):
        for a,b in product([False,True],repeat=2):
            mask=np.array([[True,a],[b,True]])
            start=np.array([[True,False],[False,False]])
            d=routes(mask,(3,4),start,np.zeros((2,2)))
            self.assertEqual(d[1,1],5 if a and b else 7 if a or b else np.inf)

    def test_two_ports(self):
        mask=np.ones((5,7),bool)
        mask[1:4,2]=False
        ports=np.zeros_like(mask)
        ports[0,0]=ports[3,5]=True
        costs=np.zeros(mask.shape)
        costs[3,5]=3
        both=routes(mask,(1,1),ports,costs)
        parts=[]
        for i,j in np.argwhere(ports):
            start=np.zeros_like(mask)
            start[i,j]=True
            parts.append(routes(mask,(1,1),start,costs))
        np.testing.assert_allclose(both,np.minimum(*parts))

    def test_beach(self):
        water=np.full((3,4),np.inf)
        water[1,0]=2
        d=coast_distance(water,(3,4))
        self.assertEqual(d[0,0],5)
        self.assertEqual(d[1,1],6)
        self.assertEqual(d[1,-1],np.inf)
