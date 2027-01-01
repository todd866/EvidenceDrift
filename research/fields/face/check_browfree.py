"""Direct contact integration. Use linear and angular momentum for recoil."""
import numpy as np
from browfree import assemble,SPACING,variants,data


def direct(mask):
    nodes,K,mass,front,rear = assemble(mask)
    x,y,z = nodes.T
    patch = (abs(x-38)<=4)&(abs(z-4)<=2)
    face = patch & (y==front[x,z])
    back = patch & (y==rear[x,z])
    r = nodes*SPACING
    r -= np.average(r,axis=0,weights=mass)
    second = (mass[:,None]*r).T@r
    inertia = np.eye(3)*np.trace(second)-second
    m,k,h = 250.,8.,.1
    old = np.zeros_like(r)
    u = old.copy()
    pos,prev = 0.,-h/np.sqrt(m)
    peak = np.zeros(2)
    for i in range(2001):
        a,b = u[face,1].mean(),u[back,1].mean()
        force = k*max(0.,pos-a)
        shift = np.average(u,axis=0,weights=mass)
        theta = np.linalg.solve(inertia,(mass[:,None]*np.cross(r,u)).sum(axis=0))
        motion = shift[1]+np.cross(theta,np.stack([r[face].mean(0),r[back].mean(0)]))[:,1]
        peak = np.maximum(peak,abs([a,b]-motion))
        if i==2000:
            assert force==0
            break
        prev,pos = pos,2*pos-prev-h*h*force/m
        rhs = -(K@u.ravel()).reshape(-1,3)
        rhs[face,1] += force/face.sum()
        old,u = u,2*u-old+h*h*rhs/mass[:,None]
    v = (u-old)/h
    p = (mass[:,None]*v).sum(0)
    L = (mass[:,None]*np.cross(r,v)).sum(0)
    rigid = p@p/mass.sum()+L@np.linalg.solve(inertia,L)
    total = np.sum(mass[:,None]*v**2)+old.ravel()@(K@u.ravel())
    return peak,rigid,total-rigid


if __name__=='__main__':
    rows = np.loadtxt('browfree.txt',skiprows=1)
    row, = rows[(rows[:,:5]==[1500,.1,38,250,8]).all(axis=1)]
    (a,r,u),(b,s,v) = map(direct,variants(data()>1500))
    print('direct residual ratios and end energies',*np.round([*list(b/a),r,s,u,v],7))
    np.testing.assert_allclose(b/a,row[9:11],rtol=0,atol=6e-7)
    np.testing.assert_allclose([r,s],row[14:16],rtol=0,atol=6e-7)
    np.testing.assert_allclose([u,v],row[16:18],rtol=0,atol=row[-1]+1.1e-6)
