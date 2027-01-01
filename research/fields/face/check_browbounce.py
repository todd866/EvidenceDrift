"""One independent full-strip time integration for the lateral reversal."""
import numpy as np
from browbounce import assemble,variants,data


def direct(mask):
    nodes,K,mass,front,rear = assemble(mask)
    x,y,z = nodes.T
    patch = (abs(x-51)<=4)&(abs(z-4)<=2)
    free = (x>1)&(x<76)
    face = (patch & (y==front[x,z]))[free]
    back = (patch & (y==rear[x,z]))[free]
    active = np.repeat(free,3)
    K = K[active,:][:,active]
    mass = np.repeat(mass[free],3)
    m,k,h = 250.,8.,.1
    old = np.zeros_like(mass)
    u = old.copy()
    pos,prev = 0.,-h/np.sqrt(m)
    peak = np.zeros(3)
    for i in range(2001):
        a,b = u[1::3][face].mean(),u[1::3][back].mean()
        force = k*max(0.,pos-a)
        peak = np.maximum(peak,[abs(a),abs(b),force])
        prev,pos = pos,2*pos-prev-h*h*force/m
        rhs = -(K@u)
        rhs[1::3] += face*(force/face.sum())
        old,u = u,2*u-old+h*h*rhs/mass
    return peak


if __name__ == "__main__":
    a,b = map(direct,variants(data()>1500))
    rows = np.loadtxt("browbounce.txt",skiprows=1)
    row, = rows[(rows[:,:5]==[1500,.1,51,250,8]).all(axis=1)]
    np.testing.assert_allclose(b/a,row[[5,6,8]],rtol=0,atol=5.1e-7)
