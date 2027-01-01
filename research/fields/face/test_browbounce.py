import unittest
import numpy as np
from scipy.sparse import csr_matrix
from browwave import impulse
from browbounce import contact,metrics


class Bounce(unittest.TestCase):
    def test_direct_coupled(self):
        # Integrate the object and two masses together without response kernels.
        h = .05
        m,k = 6.,8.
        K = np.array([[3.,-1.],[-1.,2.]])
        M = np.array([2.,3.])
        load = np.array([1.,0.])
        g = impulse(csr_matrix(K),M,load,np.eye(2),h,2000)
        x,f,u = contact(g,h,m,k)
        z = np.zeros((len(g),3))
        z[1,0] = h/np.sqrt(m)
        for i in range(1,len(z)-1):
            q = k*max(0.,z[i,0]-z[i,1])
            acc = np.r_[-q/m,(load*q-K@z[i,1:])/M]
            z[i+1] = 2*z[i]-z[i-1]+h*h*acc
        np.testing.assert_allclose(z,np.column_stack([x,u]),atol=1e-10)
        self.assertTrue(np.all(f>=0))
        self.assertGreater(metrics(g,h,m,k)[1],1)

    def test_wall(self):
        h = .005
        x,f,_ = contact(np.zeros((2001,3)),h,4.,1.)
        self.assertAlmostEqual(max(f),1.,places=5)
        self.assertAlmostEqual((x[-1]-x[-2])/h,-.5,places=5)
        self.assertEqual(f[-1],0)

    def test_same_surface(self):
        g = np.zeros((201,3))
        g[:,0] = np.arange(201)*.05
        x,f,u = contact(g,.1,2.,1.)
        # Free equal masses exchange velocity.
        self.assertLess(abs(x[-1]-x[-2]),1e-4)
        self.assertAlmostEqual((u[-1,0]-u[-2,0])/.1,1/np.sqrt(2),places=3)
