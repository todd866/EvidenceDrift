"""Recount first-crossover times in published simulation output."""
from bisect import bisect_left as left,bisect_right as right
from hashlib import sha256
from math import sqrt
from statistics import mean,median,variance
from pathlib import Path
import sys,re,pymupdf
from collections import Counter
import openpyxl


def load(path):
    assert sha256(path.read_bytes()).hexdigest()=='d2dbeda28462947aab0ddf17b8cf19886b4a7e5a6f60de3295b21c75ccc14d89'
    wb=openpyxl.load_workbook(path,read_only=True)
    data={name:sorted(vals) for name,*vals in zip(*wb.worksheets[0].values)}
    wb.close()
    assert len(data)==24 and all(len(v)==1000 and all(type(t)==int and t>0 for t in v) for v in data.values())
    for name,m in [('didkin',60.7),('djakin',99),('didneigh',177.3),('djaneigh',516.7),
                   ('didful',509.5),('djaful',698.7),('kin36',169),('kin48',128.7)]:
        assert abs(mean(data[name])-m)<=.051
    return data


def rank(a,b):
    # Independent empirical draws. Ties count half in both directions.
    wa=[(left(b,x)+right(b,x))/(2*len(b)) for x in a]
    wb=[1-(left(a,x)+right(a,x))/(2*len(a)) for x in b]
    twice=sum(left(b,x)+right(b,x) for x in a)
    ties=sum(right(b,x)-left(b,x) for x in a)
    return twice/2,ties,1-twice/(2*len(a)*len(b)),sqrt(variance(wa)/len(a)+variance(wb)/len(b))


def capped(a,b,t):
    return sum(min(x,t) for x in a)-sum(min(x,t) for x in b)


def runs(a,b):
    # Equal-sized samples. Integral of the empirical survival difference.
    assert len(a)==len(b)
    delta=0
    start=1
    sign=0
    out=[]
    for t in range(1,max(a[-1],b[-1])+1):
        delta+=right(b,t-1)-right(a,t-1)
        s=(delta>0)-(delta<0)
        if s!=sign:
            out.append((start,t-1,sign))
            start,sign=t,s
    assert delta==sum(a)-sum(b)
    return out+[(start,t,sign)]


def shifts(a,b):
    # Invert the continuity-corrected large-sample rank test for a shift.
    # Ties at a candidate shift are pooled after translating sample b.
    m,n=len(a),len(b)
    diffs=sorted(x-y for x in a for y in b)
    def accept(h):
        c=Counter(a)
        c.update(x+h for x in b)
        corr=sum(i**3-i for i in c.values())/((m+n)*(m+n-1))
        sd=sqrt(m*n*(m+n+1-corr)/12)
        u=(left(diffs,h)+right(diffs,h))/2
        return abs(u-m*n/2)<=.5+1.959963985*sd
    # Evaluate both integer shifts and the gaps between them.
    center=median(diffs)
    def bound(direction):
        lo,hi=0,2*(diffs[-1]-diffs[0]+1)
        while hi-lo>1:
            mid=(lo+hi)//2
            if accept(center+direction*mid/2):
                lo=mid
            else:
                hi=mid
        return round(center+direction*(hi+lo)/4)
    return center,bound(-1),bound(1)


def audit(data,pdf):
    assert sha256(pdf.read_bytes()).hexdigest()=='e171de63242c3b5ba49004c3409ad60df9258cb5395aa0b309bd3ade1be806d0'
    with pymupdf.open(pdf) as doc:
        page=' '.join(doc[3].get_text().split())
    intervals=[(int(l),int(h)) for l,h in re.findall(r'95% CI: \[(-?\d+), (-?\d+)\]',page)]
    assert len(intervals)==16
    print('S3 left right mean_diff normal_mean_CI HL approximate_shift_CI printed_CI')
    i=0
    for g in ('18','26','33','36','39','48','did','dja'):
        cols=[k+g if g.isdigit() else g+k for k in ('ful','neigh','kin')]
        for x,y in zip(cols,cols[1:]):
            a,b=data[x],data[y]
            delta=mean(a)-mean(b)
            half=1.96*sqrt((variance(a)+variance(b))/1000)
            print(x,y,f'{delta:.3f}',round(delta-half,2),round(delta+half,2),*shifts(a,b),*intervals[i])
            i+=1


def run(path):
    data=load(path)
    print('column mean median p90 p99 max by25 by50 by100 by500')
    for name,v in data.items():
        print(name,mean(v),median(v),v[899],v[989],v[-1],*(right(v,t) for t in (25,50,100,500)))
    print('A B mean_delta SE U_later ties earlier_half_ties placement_SE')
    for x,y in [('didkin','kin48'),('djakin','kin36'),('didkin','djakin'),
                ('didneigh','neigh48'),('djaneigh','neigh36'),
                ('didkin','didneigh'),('djakin','djaneigh'),
                ('didneigh','didful'),('djaneigh','djaful')]+[
                    ('neigh'+str(n),'ful'+str(n)) for n in (18,26,33,36,39,48)]:
        a,b=data[x],data[y]
        u,ties,win,se=rank(a,b)
        print(x,y,f'{mean(a)-mean(b):.3f}',f'{sqrt((variance(a)+variance(b))/1000):.4f}',
              u,ties,f'{win:.7f}',f'{se:.6f}')
        if (x,y) in [('didkin','kin48'),('djakin','kin36'),('didkin','djakin')]:
            print('capped A-B intervals',runs(a,b))
            for t in (25,50,100,102,103,200,500,1000):
                print('limit A_by B_by A_cap B_cap delta SE',t,right(a,t),right(b,t),
                      mean(min(v,t) for v in a),mean(min(v,t) for v in b),capped(a,b,t)/1000,
                      round(sqrt(sum(variance(min(v,t) for v in group) for group in (a,b))/1000),4))
    print('sensitivity if each round costs N units: A B mean_A mean_B earlier_half_ties')
    for x,y,n,m in [('didkin','kin48',53,48),('djakin','kin36',37,36)]:
        a,b=[n*t for t in data[x]],[m*t for t in data[y]]
        print(x,y,mean(a),mean(b),f'{rank(a,b)[2]:.7f}')


if __name__=='__main__':
    run(Path(sys.argv[1]))
    audit(load(Path(sys.argv[1])),Path(sys.argv[2]))
