"""Aggregate connectivity and camp-span bounds. No camp assignments are inferred."""
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
import sys

# file, digest, adults, camps, possible within pairs, observed within pairs,
# observed outside pairs, within weight and total weight from main text
samples=[
    ('S3','ff493f29dacd31893fe84b5e95c225b16d82ee897aa9cfbc20d2ad178b503300',
     53,7,309,181,296,9321,17555),
    ('S4','2926fd2684d0139a20d7b85e6818633ba54e44411a484c11673597fdf2aa1ad2',
     37,3,304,257,201,10439,15224)]


def partitions(n,k,lo=1):
    if k==1:
        if n>=lo:
            yield (n,)
        return
    for i in range(lo,n//k+1):
        for rest in partitions(n-i,k-1,i):
            yield (i,)+rest


def capacities(n,k,pairs):
    options=[p for p in partitions(n,k) if sum(comb(i,2) for i in p)==pairs]
    return len(options),[max(sum(p[-j:]) for p in options) for j in range(1,k+1)]


def span(size,caps):
    return next(i for i,limit in enumerate(caps,1) if size<=limit)


def profile(n,edges,removed=()):
    # Descending weight sweep. Record component merges only.
    parent=list(range(n))
    sizes=[1]*n
    total=0
    peak=1
    out=[]
    def find(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i
    for w,a,b in edges:
        if a in removed or b in removed:
            continue
        i,j=find(a),find(b)
        if i!=j:
            if sizes[i]<sizes[j]:
                i,j=j,i
            total+=sizes[i]*sizes[j]
            parent[j]=i
            sizes[i]+=sizes[j]
            peak=max(peak,sizes[i])
            out.append((w,peak,total))
    return out


def at(merges,t):
    return next(((m,c) for w,m,c in reversed(merges) if w>=t),(1,0))


def threshold(merges,limit):
    return next((w for w,m,c in merges if m>limit),0)


def load(path,pin,n):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==pin
    rows=[s.split() for s in raw.splitlines() if s.strip()]
    ids={v:i for i,v in enumerate(sorted({x for a,b,w in rows for x in (a,b)}))}
    assert len(ids)==n
    assert all(a!=b and float(w).is_integer() and float(w)>0 for a,b,w in rows)
    assert len({frozenset((a,b)) for a,b,w in rows})==len(rows)
    return sorted(((int(float(w)),ids[a],ids[b]) for a,b,w in rows),reverse=True)


def outside_bounds(edges,t,count,weight):
    """Necessary constraints only. Relax camp assignments to subsets of pairs."""
    hi=[w for w,_,_ in edges if w>=t]
    lo=[w for w,_,_ in edges if w<t]
    possible=[]
    for j in range(max(0,count-len(lo)),min(count,len(hi))+1):
        m=count-j
        lower=sum(hi[len(hi)-j:])+sum(lo[len(lo)-m:])
        upper=sum(hi[:j])+sum(lo[:m])
        if lower<=weight<=upper:
            possible.append(j)
    return min(possible),max(possible)


def run(root):
    for name,pin,n,k,pairs,inside,outside,within,total in samples:
        edges=load(root/name,pin,n)
        assert len(edges)==inside+outside and sum(w for w,a,b in edges)==total
        count,caps=capacities(n,k,pairs)
        print(name,'pairs outside_pct weight outside_pct',len(edges),round(100*outside/len(edges),2),
              total,round(100*(total-within)/total,2))
        print('feasible size distributions and capacities',count,*caps)
        profiles=[[profile(n,edges,g) for g in combinations(range(n),r)] for r in range(3)]
        ts=(1,2,4,8,16,32,64,128,256)
        print('cut pairs largest camps_at_least connected_pairs_pct worst_largest_drop1 drop2')
        for t in ts:
            peak,linked=at(profiles[0][0],t)
            print(t,sum(w>=t for w,a,b in edges),peak,span(peak,caps),round(100*linked/comb(n,2),2),
                  *(min(at(p,t)[0] for p in ps) for ps in profiles[1:]))
        print('top 24 weight and all below 16',sum(w for w,a,b in edges[:24]),sum(w for w,a,b in edges if w<16))
        print('cut surviving_pairs outside_lower outside_upper')
        for t in ts:
            print(t,sum(w>=t for w,a,b in edges),*outside_bounds(edges,t,outside,total-within))
        print('cut conservative outside floor after worst two deletions using weight totals')
        for t in (8,16,24,28,32,64):
            qualifying=[(a,b) for w,a,b in edges if w>=t]
            removed=max(sum(a in pair or b in pair for a,b in qualifying)
                        for pair in combinations(range(n),2))
            floor=outside_bounds(edges,t,outside,total-within)[0]
            print(t,len(qualifying),floor,removed,max(0,floor-removed))
        print('common weights 24 and 28',*(sum(w==t for w,a,b in edges) for t in (24,28)))
        print('mean_degree_cap cut actual_degree largest worst_drop_two')
        for degree in (4,6,8,10,12):
            t=edges[n*degree//2][0]+1
            print(degree,t,round(2*sum(w>=t for w,a,b in edges)/n,3),at(profiles[0][0],t)[0],
                  min(at(p,t)[0] for p in profiles[2]))
        print('camps_at_least cut drop1 drop2')
        for j,c in enumerate(caps[:-1],2):
            print(j,*(min(threshold(p,c) for p in ps) for ps in profiles))
        print('cut minimum and maximum largest after dropping two, median and count below two-camp guarantee')
        for t in ts:
            sizes=sorted(at(p,t)[0] for p in profiles[2])
            print(t,sizes[0],sizes[-1],sizes[len(sizes)//2],sum(s<=caps[0] for s in sizes),len(sizes))


if __name__=='__main__':
    run(Path(sys.argv[1]))
