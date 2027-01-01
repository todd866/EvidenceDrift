"""Replicate aggregate contrasts from published Bahrain tables."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from itertools import combinations
import sys
import openpyxl
import numpy as np

FILES={
2:'849be3264e0bed1801e905ad24be5edeae89435de6407042fedf7d00642e18a5',
6:'74e793470d1e12af56937c74fc56c6cd8f36e59d3748be5bd4d0074a3540f60c',
7:'f1788a5d67f6af90f4bc9a7c4186d1608ed83666fefe220b9b332d70bceb866e',
8:'4d78757469f2acf3bee528c3b6400431887d024f6bfcccc468199069fdc8d948'}
POOL='Bahrain_Tylos'
PAIR=('Levant_PPN','CHG')


def table(root,i):
    path=root/f'mmc{i}.xlsx'
    assert sha256(path.read_bytes()).hexdigest()==FILES[i]
    book=openpyxl.load_workbook(path,data_only=True,read_only=True)
    rows=list(book.worksheets[0].iter_rows(min_row=3,values_only=True))
    book.close()
    return rows


def summary(root):
    pairs=defaultdict(dict)
    for t,p,a,b,x,y,s,u,flag,*_ in table(root,7):
        assert abs(x+y-1)<1e-8 and t not in pairs[a,b]
        pairs[a,b][t]=(p,x,s,flag=='pass',min(x,y)>=0)
    assert len(pairs)==20 and all(len(v)==4 for v in pairs.values())
    return pairs


def contrasts(x):
    late=x[...,1:]
    return abs(x[...,0]-late.mean(axis=-1)),np.ptp(late,axis=-1)


def ordered(rows):
    keys=sorted(rows,key=lambda t:t.endswith('_LT'))
    assert [t.split('_')[-1] for t in keys]==['EMT','LT','LT','LT']
    return np.array([rows[k] for k in keys]).T


def main(root,out):
    screen=[(r[2],bool(r[1])) for r in table(root,2) if r[2]]
    sites=[s for s,_ in screen]
    print('site total retained')
    for s,n in sorted(Counter(sites).items()):
        print(s,n,screen.count((s,True)))
    n=sum(v for _,v in screen)
    print('sites represented under uniform draws',sorted(Counter(
        len(set(g)) for g in combinations(sites,n)).items()))
    single=defaultdict(dict)
    for t,name,p,*_ in table(root,8):
        if isinstance(p,float):
            single[name][t]=p
    print('shared single sources (min individual, group)')
    for name,v in sorted(single.items()):
        if len(v)==5:
            print(name,round(min(p for t,p in v.items() if t!=POOL),6),round(v[POOL],6))
    both=defaultdict(dict)
    for t,a,b,x,y,se,p,_ in table(root,6):
        key=tuple(sorted((a,b)))
        assert t not in both[key]
        both[key][t]=p
    print('S5 pairs and targets',len(both),sorted(Counter(map(len,both.values())).items()))
    complete=[v for v in both.values() if len(v)==5]
    for cut in [.01,.05]:
        kept=[v for v in complete if min(p for t,p in v.items() if t!=POOL)>=cut]
        print('S5 complete, individual pass, group also passes',cut,len(complete),len(kept),sum(v[POOL]>=cut for v in kept))
    pairs=summary(root)
    rng=np.random.default_rng(9521)
    records=[]
    print('S6 pair, min p, flags, absolute gap and range in pp, simulated range >= gap, range >= observed')
    for pair,v in pairs.items():
        p,x,s,flag,valid=ordered(v)
        gap,spread=contrasts(x)
        nullgap,nullspread=contrasts(rng.normal(size=(100000,4))*s)
        records.append([min(p),all(flag),all(valid),gap,spread,np.mean(nullspread>=nullgap)])
        print(*pair,*[round(float(z),6) for z in [min(p),sum(flag),100*gap,100*spread,
              np.mean(nullspread>=nullgap),np.mean(nullspread>=spread)]])
    p,flag,valid,gap,spread,rate=np.array(records).T
    for cut in [.01,.05]:
        for require in [False,True]:
            j=(p>=cut)&(valid==1)&((flag==1)|(~np.bool_(require)))
            print('S6 cut, require all flags, n, spread > gap, mean null frequency',
                  cut,require,j.sum(),sum(spread[j]>gap[j]),round(rate[j].mean(),4))
    p,x,s,_,_=ordered(pairs[PAIR])
    print('Levant CHG early, late mean, pooled p',x[0],x[1:].mean(),both[tuple(sorted(PAIR))][POOL])
    for rho in [0,.5,.9]:
        noise=rng.normal(size=(200000,4))*np.sqrt(1-rho)+rng.normal(size=(200000,1))*np.sqrt(rho)
        g,r=contrasts(noise*s)
        print('common error correlation, P(range>=observed), P(range>=gap)',rho,
              round(np.mean(r>=np.ptp(x[1:])),5),round(np.mean(r>=g),5))
    plot(pairs,out)


def plot(pairs,out):
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(7,4.2))
    for pair,v in pairs.items():
        p,x,s,flag,valid=ordered(v)
        if min(p)<.01 or not all(valid):
            continue
        a,b=contrasts(x*100)
        ax.scatter(a,b,color='#086b65' if min(p)>=.05 else '#bd672b',s=52,
                   marker='o' if all(flag) else 'x')
        if pair==PAIR:
            ax.annotate('Levant + Caucasus',(a,b),xytext=(8,0),textcoords='offset points')
    ax.plot([0,8],[0,8],ls=':',color='gray')
    ax.set(xlabel='Absolute earlier vs late mean difference (percentage points)',
           ylabel='Range within late group (points)',title='Bahrain   /   one point per source pair',xlim=(0,8),ylim=(0,36))
    ax.spines[['top','right']].set_visible(False)
    fig.tight_layout()
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
