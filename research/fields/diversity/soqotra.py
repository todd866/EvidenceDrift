"""Aggregate chronology and pairwise checks from the published supplement."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from collections import Counter
import sys
import numpy as np
import openpyxl


def load(root):
    path=root/'sq.xlsx'
    assert sha256(path.read_bytes()).hexdigest()=='c76d4914e48350ff84537acacb6c6e23949c6c024a1aa2cba03a75c1de478ce1'
    book=openpyxl.load_workbook(path,data_only=True,read_only=True)
    def tab(i):
        return [r for r in book.worksheets[i-1].iter_rows(min_row=4,values_only=True) if r[0]]
    samples={r[0]:r for r in tab(2) if r[1]}
    dates={r[0]:r for r in tab(3)}
    sites={r[0]:r[1] for r in tab(14)}
    pairs={frozenset((r[0],r[1])):r[2] for r in tab(4)}
    book.close()
    assert len(samples)==39 and set(samples)==set(sites)
    assert set(dates)=={k for k,r in samples.items() if r[4].startswith('Direct')}
    tested=set().union(*pairs)
    assert len(tested)==32 and set(pairs)==set(map(frozenset,combinations(tested,2)))
    assert all(0<=v<=1 for v in pairs.values())
    for k,d in dates.items():
        assert samples[k][7].startswith(f'{d[20]}-{d[21]}')
    return samples,dates,sites,pairs,tested


def timeline(years):
    y=np.sort(years)
    return int(y[0]),int(y[-1]),int(np.max(np.diff(y))),int(np.ptp(y[:-1]))


def comparison(keys,years,pairs):
    i,j=np.triu_indices(len(keys),1)
    p=np.array([pairs[frozenset([keys[a],keys[b]])] for a,b in zip(i,j)])
    delta=np.abs(years[i]-years[j])
    return delta,p


def graph(keys,p,cut):
    # Maximum subset with no pair below cutoff, exact branch and bound.
    keys=sorted(keys)
    adj=[{j for j,b in enumerate(keys) if a!=b and p[frozenset((a,b))]<cut}
         for a in keys]
    def search(pool,lower):
        if len(pool)<=lower:
            return lower
        u=max(pool,key=lambda i:len(adj[i]&pool))
        if not adj[u]&pool:
            return len(pool)
        lower=search(pool-{u},lower)
        return max(lower,1+search(pool-{u}-adj[u],max(0,lower-1)))
    degrees=sorted(map(len,adj),reverse=True)
    return sum(degrees)//2,degrees[:5],search(set(range(len(keys))),0)


def multiple(keys,p):
    values=np.sort([p[frozenset(pair)] for pair in combinations(keys,2)])
    n=len(values)
    ranks=np.arange(1,n+1)
    return n,min(values),sum(values<.05/n),max(ranks[values<=.05*ranks/n],default=0)


def main(root,out):
    s,d,site,p,tested=load(root)
    core=[k for k in s if s[k][1]=='Yes']
    outlier,=[k for k in s if s[k][1]=='Yes (outlier)']
    assert len(core)==27 and set(core)<=tested
    wrong=[k for k,r in d.items() if s[k][5:7]!=(r[19],r[18])]
    print('direct, discordant, discordant core, abs change in mean BP')
    print(len(d),len(wrong),len(set(core)&set(wrong)),sorted(abs(s[k][5]-d[k][19]) for k in wrong))
    print('discordant summary pairs',sorted(Counter(s[k][5:7] for k in wrong).items()))
    print('32 person pair tests, p<.05, outlier p>.05, p<.05 excluding outlier',
          len(p),sum(v<.05 for v in p.values()),sum(v>.05 and outlier in a for a,v in p.items()),
          sum(v<.05 and outlier not in a for a,v in p.items()))
    print('panel | n sites | first last max-gap span-without-latest | pairs p<.05 | >=500 yr pairs, p<.05, distinct later people')
    for name,panel in [('all',list(s)),('tested',tested),('core',core)]:
        keys=[k for k in d if k in panel]
        for source in ['summary','direct']:
            years=np.array([1950-(s[k][5] if source=='summary' else d[k][19]) for k in keys])
            print(name,source,len(keys),len({site[k] for k in keys}),timeline(years),end=' ')
            if set(keys)<=tested:
                delta,pv=comparison(keys,years,p)
                long=delta>=500
                ends={j for j,y in enumerate(years) if y-min(years)>=500}
                print(len(pv),sum(pv<.05),sum(long),sum(pv[long]<.05),len(ends))
            else:
                print('NA')
    direct=[k for k in core if k in d]
    years={k:1950-d[k][19] for k in direct}
    last=max(years,key=years.get)
    print('core full intervals latest, max earlier upper end',d[last][20:22],max(d[k][21] for k in direct if k!=last))
    print('core contextual latest bound',max(int(s[k][7].split('-')[1][:4]) for k in core if k not in d))
    print('minimum separation, pairs, distinct later people, p<.05')
    for limit in [250,400,450,500,600,700,800,900,1000]:
        edges=[(a,b) for a,b in combinations(sorted(direct,key=years.get),2) if years[b]-years[a]>=limit]
        print(limit,len(edges),len({b for a,b in edges}),sum(p[frozenset(e)]<.05 for e in edges))
    print('panel, pair count, min p, Bonferroni, BH at .05')
    for label,keys in [('tested',tested),('without outlier',tested-{outlier}),('core',core),('dated core',direct)]:
        print(label,*multiple(keys,p))
        for cut in [.001,.01,.05]:
            print('cut, edges, largest degrees, max subset with no rejection',cut,*graph(keys,p,cut))
    print('core lower SNP count quartile vs others, pairs, p<.01')
    low=set(sorted(core,key=lambda k:s[k][14])[:7])
    for n in [0,1,2]:
        vals=[p[frozenset(ab)] for ab in combinations(core,2) if len(low.intersection(ab))==n]
        print(n,len(vals),sum(v<.01 for v in vals))
    print('dated core disjoint intervals, pairs, p<.01')
    for threshold in [0,250,400,500,600,800]:
        edges=[(a,b) for a,b in combinations(sorted(direct,key=years.get),2) if d[b][20]-d[a][21]>threshold]
        print(threshold,len(edges),sum(p[frozenset(e)]<.01 for e in edges))
    print('latest endpoint, total, p<.01, minimum p')
    vals=[p[frozenset([last,k])] for k in direct if k!=last]
    print(len(vals),sum(v<.01 for v in vals),min(vals))
    plot(direct,s,d,out)


def plot(keys,s,d,out):
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(9,3.8))
    for j,k in enumerate(sorted(keys,key=lambda k:-d[k][19])):
        x,y=1950-s[k][5],1950-d[k][19]
        ax.plot([d[k][20],d[k][21]],[j,j],color='#b4c3ce',lw=3)
        ax.plot([x,y],[j,j],color='#ab532f',lw=1,ls=':')
        ax.scatter(x,j,marker='x',s=30,color='#ab532f',label='Sample summary' if not j else None)
        ax.scatter(y,j,facecolors='none',edgecolors='#005e60',s=60,label='Dating table' if not j else None)
    ax.set(yticks=[],xlabel='Calendar year CE',title='Directly dated members of the main ancestry group')
    ax.spines[['left','right','top']].set_visible(False)
    ax.legend(frameon=False,loc='center right')
    fig.tight_layout()
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
