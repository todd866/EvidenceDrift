"""Strain behind three adaptive contact patches, with a frozen-force control."""
from itertools import product
from pathlib import Path
import numpy as np
from browpads import matrices, solve
from browframe import crop, loads, factor, load_region, stiffness, CORNERS, SPACING
from browspread import response
from voxel import strain


def rays(cells, plans):
    x,y,z = cells.T
    altered = {tuple(p) for group in plans for p in group}
    pairs = []
    for a in [18,38,58]:
        for i,k in product(range(a-4,a+4),range(2,6)):
            ids = np.flatnonzero((x==i)&(z==k))
            ids = ids[np.argsort(y[ids])]
            if (np.diff(y[ids])>1).any():
                pairs.append((ids[0],ids[-1]))
    front,rear = np.array(pairs).T
    clean = [j for j in rear if tuple(cells[j]) not in altered]
    return front,rear,np.array(clean)


def extension(e):
    # Engineering shear -> symmetric strain tensor.
    s = np.zeros((*e.shape[:-1],3,3))
    for j in range(3):
        s[...,j,j] = e[...,j]
    for j,(a,b) in enumerate([(0,1),(1,2),(2,0)],3):
        s[...,a,b] = s[...,b,a] = e[...,j]/2
    return np.maximum(np.linalg.eigvalsh(s)[...,-1],0)


def measures(d):
    # d: load cases by selected elements by 24 displacement components
    centre = extension(d@strain(np.zeros(3),SPACING).T)
    gauss = [extension(d@strain(p,SPACING).T) for p in (2*CORNERS-1)/np.sqrt(3)]
    return np.stack([np.sqrt(np.mean(centre**2,axis=1)),
                     np.sqrt(np.mean(np.square(gauss),axis=(0,2))),
                     np.quantile(centre,.9,axis=1)],axis=1)


def contacts(raw,r,held,ref):
    M,W = matrices(raw,r,held,ref)
    y = ref[0][:,1]
    cases = []
    for pad,gap in product([0,5,50],[0,1,4,16]):
        H = M + pad*np.eye(len(y))
        g = gap*(y-y.min())/np.ptp(y)
        target = np.array([.25,.5,.25])
        groups = W>0
        q,t,_ = solve(H[0],g,groups,target)
        g = g-groups@t
        g -= g.min()
        results = [solve(h,g) for h in H]
        np.testing.assert_allclose(results[0][0],q,atol=1e-9)
        cases.append(results)
    return (np.array([[v[0] for v in case] for case in cases]),
            np.array([[v[1][0] for v in case] for case in cases]))


def fields(raw,r,held,ref,q):
    cells = crop(raw,r)
    masks = rays(cells,ref[1])
    nodes,index = np.unique((cells[:,None,:]+CORNERS).reshape(-1,3),
                            axis=0,return_inverse=True)
    elements = index.reshape(-1,8)
    A,dofs = stiffness(elements,SPACING)
    x,_,z = nodes.T
    fixed = (x==-r)|(x==77+r)
    if held:
        fixed |= (z==-r)|(z==8+r)
    active = np.repeat(~fixed,3)
    F = loads(nodes)
    rows = np.flatnonzero(F.sum(1)>0)
    np.testing.assert_array_equal(nodes[rows//3],ref[0])
    lookup = {tuple(p):i for i,p in enumerate(cells)}
    result = []
    for j,plan in enumerate([None,*ref[1]]):
        K = A
        if plan is not None:
            extra,_ = stiffness(elements[[lookup[tuple(p)] for p in plan]],SPACING)
            extra.resize(A.shape)
            K = A+.2*extra
        b = np.zeros((len(active),2*len(q)))
        b[rows] = np.vstack([q[:,j],q[:,0]]).T
        u = np.zeros_like(b)
        u[active] = factor(K[active,:][:,active].tocsr())(b[active])
        assert abs((K@u-b)[active]).max()<1e-8
        result.append(np.hstack([measures(u[dofs[m]].transpose(2,0,1)) for m in masks]))
    return np.array(result), [len(m) for m in masks]


def report(raw):
    ref = response(raw,0,False)[2]
    print('r held pad gap | travel front rear clean rearGauss rearP90 frozenRear | rear change centre mix (%)')
    for r,held in product([0,8],[False,True]):
        q,t = contacts(raw,r,held,ref)
        v,counts = fields(raw,r,held,ref,q)
        print('front rear clean',*counts)
        delta = 100*(v[2]-v[1])/v[0]
        travel = 100*(t[:,2]-t[:,1])/t[:,0]
        changes = 100*(v[1:,:len(q),3]/v[0,:len(q),3]-1)
        for i,(pad,gap) in enumerate(product([0,5,50],[0,1,4,16])):
            values = [travel[i],*delta[i,[0,3,6,4,5]],delta[i+len(q),3],*changes[:,i]]
            print(r,int(held),pad,gap,*(f'{x:.5f}' for x in values),flush=True)


if __name__ == '__main__':
    report(load_region())
