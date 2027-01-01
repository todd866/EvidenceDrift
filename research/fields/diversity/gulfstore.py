"""A receives the other three deliveries at its sole opening in each cycle."""
import sys
import numpy as np
import matplotlib.pyplot as plt
from gulflearn import SPEED, M, SIZES

GRID = np.indices((M,)*3)
SHIFTS = [tuple(-SPEED[1:]), (1,0,0), (0,1,0), (0,0,1)]


def ages():
    # Phases at A's opening. Go back to each supplier's latest feasible visit.
    return np.stack([np.argmax([(x-v*t)%M < w for t in range(M)],axis=0)
                     for x,v,w in zip(GRID,SPEED[1:],SIZES[1:])])


def transition(p, success, reset):
    move=p*(1-success)/8
    q=p*success
    for vec in SHIFTS:
        for sign in (-1,1):
            q+=np.roll(move,tuple(sign*x for x in vec),(0,1,2))
    return (1-reset)*q+reset/p.size


def stationary(success, reset=.02):
    p=np.full(success.shape,1./success.size)
    for k in range(5000):
        q=transition(p,success,reset)
        if np.abs(q-p).sum() < reset*1e-10:
            return q
        p=q
    raise RuntimeError('stationary residual')


def rates(limit, failure=0., separate=False, reset=.02):
    a=ages()
    lag=a.max(axis=0)
    exposure=a.sum(axis=0) if separate else lag
    success=(lag<=limit)*(1-failure)**exposure
    p=stationary(success,reset)
    completed=p*success
    # Probability of falling into one time bin under a uniform random boundary.
    same=[(completed*np.maximum(0,1-lag/b)).sum() for b in (1,3,11,110)]
    return np.array([success.mean(),completed.sum(),*same,(completed*lag).sum()/completed.sum()])


def main(chart):
    lag=ages().max(axis=0)
    print('minimum lag counts',np.bincount(lag.ravel()))
    print('limit hazard independent_losses uniform learned same1 same3 same11 same110 mean_lag')
    series={}
    for hazard,sep in [(0.,False),(.1,False),(.5,False),(.5,True),(.9,False)]:
        rows=[]
        for limit in range(lag.max()+1):
            row=rates(limit,hazard,sep)
            print(limit,hazard,sep,*np.round(row,7))
            rows.append(row)
        series[hazard,sep]=np.array(rows)
    fig,ax=plt.subplots(1,2,figsize=(10,4.2),layout='constrained',sharey=True)
    for key,label in zip(series,['No loss','10% shared','50% shared','50% independent','90% shared']):
        ax[0].plot(100*series[key][:,1],'.-',label=label)
    for i,label in enumerate(['All completed','Exact meeting','3 slots','11 slots','110 slots'],1):
        ax[1].plot(100*series[0.,False][:,i],'.-',label=label)
    ax[0].set(title='Delivery risk per slot',ylabel='Share of cycles (%)')
    ax[1].set_title('Deliveries grouped by time bin, no loss')
    for axis in ax:
        axis.set(xlabel='Maximum wait in slots',ylim=(-3,104))
        axis.legend(frameon=False,fontsize=8)
    fig.savefig(chart,dpi=145)


if __name__=='__main__':
    main(sys.argv[1])
