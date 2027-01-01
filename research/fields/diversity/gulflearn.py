"""Different clock speeds. A failed meeting triggers one random adjustment."""
import sys
import numpy as np
import matplotlib.pyplot as plt
from gulfphase import M, SIZES, X

SPEED = np.array([1,4,2,3])
SHAPE = (M,)*4
N = M**4


def hits(speed=SPEED, participants=(0,1,2,3)):
    count = np.zeros(N, dtype=int)
    for t in range(M):
        ok = (X+t*speed)%M < SIZES
        count += ok[:,participants].all(axis=1)
    return count.reshape(SHAPE)


def reachable(success, payers):
    return float(success.any(axis=payers).mean())


def advance(mass, hold, payers):
    moving = mass * (~hold)
    out = mass * hold
    for axis in payers:
        out += (np.roll(moving,1,axis)+np.roll(moving,-1,axis))/(2*len(payers))
    return out


def evaluate(success, hold, payers, shock, tolerance=1e-10):
    # Distribution since a reset. Successful states retain their mass.
    # Roll only survivors that have yet to enter a holding state.
    if not np.array_equal(success,hold):
        assert np.all(hold | ~success)
    active = (~hold).astype(float)/N
    at_goal = float(success.mean())
    moves = 0.
    prob = 1.

    for k in range(100000):
        moves += shock * prob * active.sum()
        nxt = advance(active,hold,payers)
        prob *= 1-shock
        at_goal += prob * nxt[success].sum()
        active = nxt * (~hold)
        if prob*active.sum() < tolerance:
            return at_goal, float(moves), k+1
    raise RuntimeError('tail')


def residue_count(v, w, width1=3, width2=4):
    # If two fixed calendars have offsets x,y, then w*x-v*y is conserved.
    # Since M is prime and speeds are nonzero, every point on that line is visited.
    return len({(w*a-v*b)%M for a in range(width1) for b in range(width2)})


def main(chart):
    count=hits()
    assert count.max()==1
    success=count>0
    base=success.mean()
    print('opens, states, independent fraction', count.sum(),N,round(base,7))
    print('payers, ceiling, shock, success, gain, expected changes, iterations')
    labels=['A','B','C','D','AB','AC','ABC','ABCD']
    groups=[(0,),(1,),(2,),(3,),(0,1),(0,2),(0,1,2),(0,1,2,3)]
    result=[]
    for label, axes in zip(labels,groups):
        row=[]
        for shock in [.25,.1,.02,.005]:
            score, moves, steps=evaluate(success,success,axes,shock)
            print(label,*np.round([reachable(success,axes),shock,score,score/base,moves],6),steps)
            assert abs(1-score-moves) < 1e-8
            row.append(score)
        result.append(row)
    for widths in [(3,4),(2,4)]:
        cnt = np.array([residue_count(v,w,*widths) for v in range(1,M) for w in range(1,M)])
        print('fixed widths',widths,'coverage bins 0 to 11',np.bincount(cnt,minlength=12))
    for label,axes,row in zip(labels,groups,result):
        rate = row[2]
        print('per adjustment net break-even cost versus independent',label,
              round(float((rate-base)*len(axes)/(4*(1-rate))),6))
    for size in [2,3,4]:
        hold=hits(participants=tuple(range(size)))>0
        score, moves, _=evaluate(success,hold,groups[-1],.02)
        print('report size, hold share, success, moves',size,*np.round([hold.mean(),score,moves],6))
    for v in range(1,M):
        for w in range(1,M):
            assert abs(reachable(hits(np.array([1,4,v,w]))>0,(0,1))*M-residue_count(v,w)) < 1e-10
    for speed in [np.array([1,2,1,2]),np.array([1,1,1,1]),np.array([1,4,3,2]),np.array([1,7,3,5])]:
        alt=hits(speed)>0
        print('speeds',speed,'ceilings',np.round([reachable(alt,p) for p in groups],5),
              'all payers .02',round(evaluate(alt,alt,groups[-1],.02)[0],6))
    fig,(ax,bx)=plt.subplots(1,2,figsize=(10,4.4),layout='constrained')
    heights=[reachable(success,p) for p in groups]
    ax.bar(labels,100*np.array(heights),color='#3f7371')
    ax.set(title='Can the groups ever meet?',ylabel='Initial states with a reachable opening (%)',
           xlabel='Groups allowed to change timing')
    for idx in [0,4,6,7]:
        bx.plot([4,10,50,200],100*np.array(result[idx]),'o-',label=labels[idx])
    bx.set(xscale='log',title='Can they find the timing before disruption?',xlabel='Mean cycles between resets',
           ylabel='Cycles with a joint opening (%)')
    bx.set_xticks([4,10,50,200],labels=['4','10','50','200'])
    bx.legend(frameon=False)
    fig.savefig(chart,dpi=145)


if __name__ == '__main__':
    main(sys.argv[1])
