"""A finite model of heterogeneous calendars and recovery by two reports."""
from itertools import product, combinations
import sys
import matplotlib.pyplot as plt
import numpy as np

M = 11
SIZES = np.arange(1,5)
X = np.array(list(product(range(M),repeat=4)))


def phase(x):
    return (x[...,0]+x[...,1]-x[...,2]-x[...,3])%M


def distance(x):
    return np.minimum(x%M,(-x)%M)


def step(x, target, payer):
    delta = (phase(x)-target+M//2)%M-M//2
    y=x.copy()
    y[...,payer] = (x[...,payer] - np.sign(delta)*(1 if payer<2 else -1))%M
    return y


def transition(target, chance, shock):
    # A shock redraws one offset uniformly. Otherwise a successful report
    # moves the relationship one slot closer, independently of local phases.
    T = np.eye(M)*(1-chance)
    r = np.arange(M)
    delta=(r-target+M//2)%M-M//2
    T[r,r-np.sign(delta)] += chance
    return (1-shock)*T + shock/M


def stationary(T):
    p=np.linalg.solve(np.eye(M)-T.T+np.ones((M,M)),np.ones(M))
    assert np.allclose(p@T,p) and np.isclose(p.sum(),1) and p.min()>=-1e-12
    return p


def check():
    r = phase(X)
    counts=[]
    for val in range(M):
        part=X[r==val]
        assert len(part)==M**3
        for n in (1,2,3):
            for ids in combinations(range(4),n):
                _, multiplicity = np.unique(part[:,ids],axis=0,return_counts=True)
                assert len(multiplicity)==M**n and np.all(multiplicity==M**(3-n))
        counts.append(np.all(part<SIZES,axis=1).sum())
    return np.array(counts)


def main(chart):
    count=check()
    target=int(count.argmax())
    print('successful states per 1331 by residual',count,'chosen',target)
    print('all residuals, availability among 14641',count.sum())
    print('chance, shock, on target, complete per 1000, ratio to independent, steps per round')
    for chance in [0,.1,.25,.5,1]:
        for shock in [.01,.1,.25]:
            p=stationary(transition(target,chance,shock))
            print(chance,shock,*np.round([p[target],p@count*1000/M**3,p@count/count.mean(),
                                         chance*(1-p[target])],5))
    # A report that requires joint availability can never leave a zero-success
    # residual without external disturbance.
    print('initially blocked residuals',np.flatnonzero(count==0))
    fig, (ax,bx)=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
    ax.bar(np.arange(M),count,color='#266b75')
    ax.axhline(count.mean(),ls='--',color='#b44d29',label='Independent mean')
    ax.set(xticks=range(M),xlabel='Difference between pair sums (mod 11)',ylabel='Joint openings per 1,331 states',
           title='Same singles, pairs and triples')
    ax.legend(frameon=False,fontsize=9)
    for shock in [.01,.1,.25]:
        grid=np.linspace(0,1,101)
        gains=[stationary(transition(target,c,shock))@count/count.mean() for c in grid]
        bx.plot(grid,gains,label=f'{100*shock:.0f}% disruption')
    bx.set(title='Recovery with advance reports',xlabel='Chance of acting on reports per round',
           ylabel='Joint openings relative to independence')
    bx.legend(frameon=False)
    fig.savefig(chart,dpi=145)


if __name__ == '__main__':
    main(sys.argv[1])
