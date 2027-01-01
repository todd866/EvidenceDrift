"""Common sites, supports and forces on nested Halle meshes."""
import sys
import numpy as np
from hallefront import adapt, reduce_scan
from browrear import crop, response, rays, extension, strain, CORNERS, SPACING, stiffness, factor
from browspread import grid

CUTS = (384,512,640)


def keys(a):
    return set(map(tuple,a))


def model(counts,cut):
    raw = adapt(counts,52,cut)
    front,plans = response(raw,0,False)[2]
    cells = crop(raw,8)
    rear = cells[rays(cells,plans)[1]]
    nodes,index = np.unique((cells[:,None,:]+CORNERS).reshape(-1,3),axis=0,return_inverse=True)
    return cells,nodes,index.reshape(-1,8),keys(front),keys(rear),keys(plans[1])


def indices(arr,points):
    lookup = {tuple(p):i for i,p in enumerate(arr)}
    return np.array([lookup[p] for p in sorted(points)])


def forces(nodes,points):
    ids = indices(nodes,points)
    F = np.zeros((3*len(nodes),3))
    for j,x in enumerate([18,38,58]):
        patch = ids[abs(nodes[ids,0]-x)<=4]
        F[3*patch+1,j] = 1/len(patch)
    np.testing.assert_allclose(F.sum(0),1)
    assert np.count_nonzero(F)==len(points)
    return F


def solve(K,F,active):
    u = np.zeros_like(F)
    u[active] = factor(K[active,:][:,active].tocsr())(F[active])
    assert abs((K@u-F)[active]).max()<1e-8
    return u


def readout(u,dofs,selected,P):
    basis = strain(np.zeros(3),SPACING)@u[dofs[selected]]
    e = np.einsum('lcj,pj->plc',basis,P)
    return np.sqrt(np.mean(extension(e)**2,axis=1))


def evaluate(m,sites,support,readings,plan,P,excluded,shared):
    cells,nodes,elements,_,rear,local = m
    active = np.ones(len(nodes),bool)
    active[indices(nodes,support)] = False
    active = np.repeat(active,3)
    F = forces(nodes,sites)
    assert not F[~active].any()
    A,dofs = stiffness(elements,SPACING)
    baseline = solve(A,F,active)
    masks = [indices(cells,s) for s in (readings,rear,rear-excluded,shared,rear-plan)]
    def outcomes(u):
        disp = np.sum((P@(F.T@u))*P,axis=1)
        return np.array([disp,*[readout(u,dofs,mask,P) for mask in masks]])
    base = outcomes(baseline)
    assert base.min()>0
    results = []
    for group in [plan,local]:
        if group==plan and results:
            results.append(results[0])
            continue
        extra,_ = stiffness(elements[indices(cells,group)],SPACING)
        extra.resize(A.shape)
        v = solve(A+.2*extra,F,active)
        assert np.linalg.eigvalsh(F.T@(baseline-v)).min()>-1e-8
        results.append(100*(outcomes(v)/base-1))
    return np.array(results)


def report(counts):
    models = [model(counts,c) for c in CUTS]
    sites,rear,common = [set.intersection(*(m[i] for m in models)) for i in [3,4,5]]
    plan = models[-1][5]
    excluded = set.union(*(m[5] for m in models))
    untouched = rear-excluded
    print("local rear outside union",*[len(m[4]-excluded) for m in models])
    print('shared surface, rear, unaltered rear, shared mix',len(sites),len(rear),len(untouched),len(common))
    assert len(plan)==323 and all(plan<=keys(m[0]) for m in models)
    print('surface by patch',*[sum(abs(x-a)<=4 for x,y,z in sites) for a in [18,38,58]])
    P,_ = grid(20)
    middle = np.flatnonzero((P==[.25,.5,.25]).all(1)).item()
    for held in [False,True]:
        support = {tuple(p) for p in models[-1][1] if p[0] in (-8,85) or held and p[2] in (-8,16)}
        print('four faces',held,'fixed nodes',len(support))
        out = np.array([evaluate(m,sites,support,untouched,plan,P,excluded,rear) for m in models])
        for i,j,name in [(0,0,'movement'),(0,1,'fixed'),(0,2,'own rear'),
                         (0,3,'own unaltered'),(0,4,'shared incl targeted'),
                         (1,1,'own plan'),(1,2,'both local')]:
            changes = out[:,i,j]
            win = changes < 0
            print(name,'reductions',*win.sum(1),'all',win.all(0).sum(),'none',(~win).all(0).sum(),
                  'middle %',*(f'{v:.4f}' for v in changes[:,middle]),flush=True)
        for k,cut in enumerate(CUTS):
            stages = out[k,0,[1,3,5,2]]
            print(cut,'matched, outside union, outside fixed plan, all: sizes',
                  len(untouched),len(models[k][4]-excluded),len(models[k][4]-plan),len(models[k][4]),
                  'wins',*(stages<0).sum(axis=1),'switches',*(stages[1:]*stages[:-1]<0).sum(axis=1))
            a = out[k,0,1]
            assert abs(a).min()>1e-8
            print(cut,'switch from local clean to local all',sum(out[k,0,3]*out[k,0,2]<0))
            print(cut,'fixed range %',f'{a.min():.4f}',f'{a.max():.4f}',
                  'switch readout, plan, both, local clean, shared all',*[sum(a*out[k,i,j]<0) for i,j in [(0,2),(1,1),(1,2),(0,3),(0,4)]])


if __name__ == '__main__':
    report(reduce_scan(sys.argv[1]))
