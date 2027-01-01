import unittest
import numpy as np
from scipy.sparse import csr_matrix
from browwave import impulse,pulse


class Dynamics(unittest.TestCase):
    def test_exact_discrete_mode(self):
        for h in (.2,.1):
            t = np.arange(201)*h
            y = impulse(csr_matrix([[2.]]),np.array([2.]),np.ones(1),np.eye(1),h,200)
            angle = 2*np.arcsin(h/2)
            exact = h*np.sin(angle*np.arange(201))/(2*np.sin(angle))
            np.testing.assert_allclose(y[:,0],exact,atol=1e-12)
            self.assertLess(max(abs(y[:,0]-.5*np.sin(t))),h*h)

    def test_direct_drive(self):
        K = np.array([[3.,-1.],[-1.,2.]])
        m = np.array([2.,3.])
        h = .2
        f = np.array([1.,0.])
        trace = impulse(csr_matrix(K),m,f,np.eye(2),h,100)
        forces = np.sin(np.pi*np.arange(31)/30)
        forces /= forces.sum()*h
        u = np.zeros((101,2))
        for i in range(100):
            load = forces[i]*f if i<31 else 0
            u[i+1] = 2*u[i]-u[i-1]+h*h*(load-K@u[i])/m
        np.testing.assert_allclose(pulse(trace,h,6),u,atol=1e-12)

    def test_time_step_rejection(self):
        with self.assertRaises(AssertionError):
            impulse(csr_matrix([[4.]]),np.ones(1),np.ones(1),np.eye(1),1.,20)
