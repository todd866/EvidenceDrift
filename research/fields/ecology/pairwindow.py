"""Aggregate human group counts and an idealised schedule on a virtual task."""
from math import comb
from itertools import permutations,product
import numpy as np
from crosssearch import BASE,process


def outcomes(n,a,b,both):
    cells=(n-a-b+both,a-both,b-both,both)
    assert min(cells)>=0
    return cells


def fisher(n,x,y):
    # Two equal-sized groups. Condition on the total number of successes.
    s=x+y
    weights={i:comb(n,i)*comb(n,s-i) for i in range(max(0,s-n),min(n,s)+1)}
    return sum(k for k in weights.values() if k<=weights[x])/sum(weights.values())


def batch(p,m):
    """m simultaneous choices with no within-trial feedback."""
    q=np.zeros_like(p)
    for k in range(15):
        i,j=divmod(k,4)
        a=p[k,k+4] if i<3 else 0
        b=p[k,k+1] if j<3 else 0
        none=(1-a-b)**m
        q[k,k]=none
        if a:
            q[k,k+4]=(1-b)**m-none
        if b:
            q[k,k+1]=(1-a)**m-none
        if a and b:
            q[k,k+5]=1-(1-a)**m-(1-b)**m+none
    q[15,15]=p[15,15]**m
    q[15,16]=1-q[15,15]
    q[16,16]=1
    assert q.min()>-1e-12 and np.allclose(q.sum(axis=1),1)
    return q


def pool(v,teams=3):
    """Union of independent repertoires, including any previous completion."""
    cdf=v[:16].reshape(4,4).cumsum(axis=0).cumsum(axis=1)**teams
    mass=np.diff(np.diff(np.pad(cdf,((1,0),(1,0))),axis=0),axis=1)
    return np.r_[mass.ravel(),1-(1-v[16])**teams]


def schedule(p,T=72):
    pair,all_six=batch(p,2),batch(p,6)
    v=np.eye(17)[0]
    for t in range(T+1):
        end=pool(v)@np.linalg.matrix_power(all_six,T-t)
        assert np.isclose(end.sum(),1) and min(end)>-1e-10
        none=end[:16].reshape(4,4)[:3,:3].sum()
        yield 1-none,end[15]+end[16],end[16]
        v=v@pair


def split_chance(r,p):
    # Three independent teams, choosing A, B or neither.
    return 1-(1-r*p)**3-(1-r*(1-p))**3+(1-r)**3


def run():
    # Aggregate counts transcribed from Results and Fig. 2, Derex & Boyd 2016.
    print('none A_only B_only both')
    full=outcomes(12,6,4,0)
    partial=outcomes(12,11,8,7)
    print('full',*full)
    print('delayed',*partial)
    print('two-sided conditional Fisher any, both',fisher(12,10,12),fisher(12,0,7))
    print('two-sided 95% exact endpoints zero/12 upper, seven/seven lower',
          1-.025**(1/12),.025**(1/7))
    for r in (.5,.75,.9,1):
        for p in (.5,.75,.9):
            print('simple r bias both',r,p,round(split_chance(r,p),6))
    print('mode delayed_trials any3_min_max both3_min_max combined_min_max')
    for mode,f in [('independent',0),('pair',0),('sequential',0),('reject',0),
                   ('same-risk',.01),('same-risk',.1),('same-risk',.5),('same-risk',1)]:
        values=np.array([list(schedule(process(a+b,mode,f))) for a,b in
                         product(permutations(BASE),repeat=2)])
        if f:
            mode+=str(f)
        for t in range(0,73,12):
            print(mode,t,*(f'{x:.6f}' for y in values[:,t,:].T for x in (min(y),max(y))))
        index=values[:,:,2].argmax(axis=1)
        peaks=values[:,:,2].max(axis=1)
        delta=values[:,36,2]-values[:,0,2]
        print(mode,'peak trial range',index.min(),index.max(),'peak probability range',
              round(float(min(peaks)),6),round(float(max(peaks)),6),
              'gain at 36',round(float(min(delta)),6),round(float(max(delta)),6))


if __name__=='__main__':
    run()
