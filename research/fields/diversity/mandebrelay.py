"""Periodic freight handoffs on fixed routes. Units are tide bins unless stated."""
import sys
from pathlib import Path
import numpy as np
from scipy.ndimage import minimum_filter1d
from mandebflow import geometry,trips,RULES,PERIOD,INF,schedule


def advance(elapsed,walk,wait,leg):
    # For each original launch and next launch phase, earliest elapsed time.
    n=len(leg)
    moved=np.roll(elapsed,walk,axis=1)+walk
    ext=np.concatenate([moved[:,-wait:],moved],axis=1) if wait else moved
    index=np.arange(n+wait)
    ready=minimum_filter1d(ext-index,wait+1,axis=1,origin=wait//2)[:,wait:]+index[wait:]
    y,x=np.where((ready<INF)&(leg<INF))
    result=np.full_like(elapsed,INF)
    np.minimum.at(result,(y,(x+leg[x])%n),ready[y,x]+leg[x])
    return result


def blocks(times,land,wait,carry=True):
    # Crew i:j starts at previous arrival beach, walks to leg i and
    # returns across the same strip at the end of its duty.
    n=times.shape[1]
    k=len(times)//2
    phase=np.arange(n)
    out={}
    for i in range(k):
        walk=land[i-1] if i else 0
        start=times[i,(phase+walk)%n]+walk
        elapsed=np.full((n,n),INF)
        ok=start<INF
        if i and carry:
            np.fill_diagonal(elapsed,0)
            elapsed=advance(elapsed,walk,wait,times[i])
        else:
            elapsed[phase[ok],(phase[ok]+start[ok])%n]=start[ok]
        for j in range(i+1,k+1):
            if j>i+1:
                elapsed=advance(elapsed,land[j-2],wait,times[j-1])
            back=schedule(times[2*k-j:2*k-i],land[2*k-j:2*k-i-1],wait)
            turn=land[k-1]
            home=np.minimum.reduce([np.roll(back,-turn-w)+turn+w+walk for w in range(wait+1)])
            y,x=np.where((elapsed<INF)&(home<INF))
            out[i,j]=(y,x,elapsed[y,x],elapsed[y,x]+home[x])
    return out


def options(allblocks,n,cycles):
    return {key:tuple(a[duty<=cycles*n] for a in (y,x,travel,duty))
            for key,(y,x,travel,duty) in allblocks.items()}


def chain(blocks,n,k,hold):
    # Work backwards. For each partition and launch phase, minimise delivery
    # time, breaking ties by total crew duty. Keep choices for a witness.
    nodes={(): (np.zeros(n,int),np.zeros(n,int),None)}
    for i in reversed(range(k)):
        for suffix,(rest,labor,_) in list(nodes.items()):
            j=suffix[0] if suffix else k
            if j<=i:
                continue
            y,x,t,d=blocks[i,j]
            if not len(y):
                continue
            if suffix:
                # The next crew picks up no later than hold bins after deposit.
                offsets=np.arange((hold[j] if isinstance(hold,dict) else hold)+1)[:,None]
                p=(np.arange(n)+offsets)%n
                costs=(rest[p]+offsets)*INF+labor[p]
                delay=costs.argmin(axis=0)[x]
            else:
                delay=np.zeros_like(t)
            p=(x+delay)%n
            time=t+delay+rest[p]
            duty=d+labor[p]
            best=np.full(n,INF*INF,dtype=np.int64)
            score=time*INF+duty
            np.minimum.at(best,y,score)
            if np.min(best)>=INF*INF:
                continue
            idx=np.full(n,-1)
            good=score==best[y]
            idx[y[good]]=np.flatnonzero(good)
            nodes[(i,)+suffix]=(best//INF,best%INF,np.stack([t[idx],d[idx],delay[idx]],axis=1))
    return nodes


def winner(nodes,n,k):
    choices=[]
    for key,(times,duties,_) in nodes.items():
        if key and key[0]==0:
            s=np.argmin(times*INF+duties)
            choices.append((len(key),int(times[s]),int(duties[s]),key,int(s)))
    if not choices:
        return None
    crews,t,d,key,s=min(choices)
    rows=[]
    for i in range(crews):
        travel,duty,delay=nodes[key[i:]][2][s%n]
        rows.append((key[i]+1,(*key,k)[i+1],int(s),int(s+travel),int(s+duty),int(delay)))
        s+=travel+delay
    return crews,t,d,len(choices),rows


def run(g,n,wait_hours,verbose=False,**params):
    times,land=trips(g,n=n,**params)
    k=len(times)//2
    wait=int(wait_hours*n/PERIOD)
    raw=blocks(times,land,wait)
    dt=PERIOD/n
    print('legs bins wait',k,n,wait,params)
    for cycles in [1,2,3,6]:
        opts=options(raw,n,cycles)
        for hours in [0,2,PERIOD]:
            hold=int(hours/dt+1e-8)
            res=winner(chain(opts,n,k,hold),n,k)
            if res:
                crews,t,d,ways,rows=res
                print(cycles,hours,ways,crews,round(t*dt,2),round(d*dt,2),[r[1] for r in rows])
                if verbose and cycles<=2:
                    print('  first last pickup deposit home storage',rows)
            else:
                print(cycles,hours,'none')
    return raw


def rotations(raw,n,k,hold,recovery=0,periods=1):
    # At a given beach and pickup phase, minimise the total size of
    # a rotating roster. Crews never serve two different stretches.
    best=[np.full(n,INF) for i in range(k)]+[np.zeros(n,int)]
    direct=INF
    for i in reversed(range(k)):
        for j in range(i+1,k+1):
            y,x,t,d=raw[i,j]
            need=(d+recovery+periods*n-1)//(periods*n)
            if i==0 and j==k and len(need):
                direct=int(need.min())
            after=minimum_filter1d(best[j],hold+1,mode='wrap',origin=-((hold+1)//2))
            np.minimum.at(best[i],y,need+after[x])
    return int(best[0].min()),direct


def sensitivity(g,n,wait,**kw):
    times,land=trips(g,n=n,**kw)
    k=len(times)//2
    raw=blocks(times,land,int(wait*n/PERIOD))
    if k==6 and not kw:
        opts=options(raw,n,1)
        w=int(2*n/PERIOD)
        print('single storage sites',n,[j for j in range(1,6) if winner(chain(opts,n,k,{v:w*(v==j) for v in range(1,6)}),n,k)])
        opts=options(raw,n,2)
        for j in range(1,6):
            valid={key:val if key[0]!=j else tuple(a[:0] for a in val) for key,val in opts.items()}
            win=winner(chain(valid,n,k,w),n,k)
            print('bypass',n,j,win[0] if win else '-')
    print('rosters: legs, bins, wait, parameters, recovery h, periods, immediate / stored / through')
    for recovery in [0,6]:
        for periods in [1,2]:
            def sizes(h):
                return rotations(raw,n,k,int(h*n/PERIOD),int(np.ceil(recovery*n/PERIOD)),periods)
            a,d=sizes(0)
            b,_=sizes(2)
            print(k,n,wait,kw,recovery,periods,*[v if v<INF else '-' for v in [a,b,d]])


def plot(rows,out):
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(9,4),layout='constrained')
    start=rows[0][2]
    dt=PERIOD/300
    for j,(_,_,a,b,c,h) in enumerate(rows):
        for x,y,col,label in [(a,b,'#166a74','Carrying goods'),(b,c,'#97c3c4','Turn and return')]:
            ax.barh(j,(y-x)*dt,left=(x-start)*dt,color=col,height=.54,label=label if j==0 else None)
        if h:
            ax.barh(j+.34,h*dt,left=(b-start)*dt,height=.12,color='#b54814',
                    label='Goods waiting' if j==0 else None)
        ax.plot([(a-start)*dt+PERIOD]*2,[j-.3,j+.3],color='black',lw=2,
                label='Next pickup' if j==0 else None)
    ax.set(yticks=range(len(rows)),yticklabels=[f'Crew {i+1}' for i in range(len(rows))],
           xlabel='Hours after first departure',title='One shipment through six crews • new shipment every 12.42 hours')
    ax.invert_yaxis()
    ax.legend(loc='lower left',fontsize=8)
    ax.spines[['right','top']].set_visible(False)
    fig.savefig(out,dpi=160)


def main(root,out):
    for rule in RULES[1:3]:
        g=geometry(root,rule)
        for wait in [2,4]:
            raw=run(g,300,wait,True)
            if wait==2 and len(g[0])==6:
                opts=options(raw,300,1)
                res=winner(chain(opts,300,6,48),300,6)
                plot(res[-1],out)
                for cycles in [1,2]:
                    limited=options(raw,300,cycles)
                    for j in range(1,6):
                        for mode in ['only','except','no exchange']:
                            storage={v:48*int((v==j) if mode=='only' else (v!=j)) for v in range(1,6)}
                            valid={key:val for key,val in limited.items() if mode!='no exchange' or key[0]!=j}
                            if mode=='no exchange':
                                valid.update({key:tuple(a[:0] for a in val) for key,val in limited.items() if key[0]==j})
                            win=winner(chain(valid,300,6,storage),300,6)
                            print('cycles',cycles,mode,j,'crews',win[0] if win else '-')
                for bins in range(49):
                    if winner(chain(opts,300,6,bins),300,6):
                        print('minimum storage bins',bins)
                        break
        for n in [150,300,600]:
            sensitivity(g,n,2)
        for kw in [dict(amp=.2),dict(amp=.6),dict(speed=.75),dict(pace=2),dict(axis=0)]:
            sensitivity(g,300,2,**kw)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
