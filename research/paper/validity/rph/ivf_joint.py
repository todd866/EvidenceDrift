"""Constructive sensitivity analysis, restricted family of synthetic count tables."""
from itertools import product
from math import erfc,log,sqrt
from ivf_gee import A,B,squares,variance
import csv
import sys


def score(ea,eb,x,y):
    return erfc(abs(log((ea/456)/(eb/474)))/sqrt(2*(x+y)))


def family(arm):
    # All later events are in cycle two. Some mild events recur once.
    # Severe and moderate cases never recur. First mild cases have one
    # or two assessments. Cross-grade repeats are introduced by expand().
    depth,n,severe,f=arm
    sq=squares(depth)-3*(sum(depth)-n)
    mild,first,early,mod=(18,8,1,0) if arm==A else (40,29,3,11)
    total=mild+severe+mod
    for repeats in range(min(first,mild-first)+1):
        for two in range(repeats,first+1):
            m=first+two+2*(mild-first)
            s=early*f+2*(severe-f)
            vm=variance((depth,n,mild,first),mild+2*repeats,m,sq)
            va=variance((depth,n,total,0),total+2*repeats,m+s+2*mod,sq)
            yield repeats,two,vm,va


def expand(arm):
    total,late_mild,first_mod,late_mod=(24,10,0,0) if arm==A else (56,11,7,4)
    for r,k,vm,va in family(arm):
        # Match depth-two first mild events to later severe or moderate.
        # Match first moderate events to later mild. These pools are disjoint.
        limit=min(k-r,late_mod+2)+min(first_mod,late_mild-r)
        for cross in range(limit+1):
            yield (r,k,cross),vm,va+2*cross/total**2


def build(arm,key):
    """Grouped synthetic histories. Dot is an observed negative, ? missing."""
    from collections import Counter
    r,k,cross=key
    depth,n,_,_=arm
    m,l,moderate,later,severe,early=(8,10,0,0,4,1) if arm==A else (29,11,7,4,3,3)
    ms=min(cross,k-r,2)
    mt=min(cross-ms,k-r-ms,later)
    tm=cross-ms-mt
    h=Counter()
    for row,num in [('m',m-k),('mm',r),('ms',ms),('mt',mt),('tm',tm),
                    ('m.',k-r-ms-mt),('t.',moderate-tm),('s'+'.'*(early-1),severe),
                    ('.m',l-r-tm),('.t',later-mt),('.s',2-ms),('.?',sum(depth)-n)]:
        if num<0:
            raise ValueError('infeasible history')
        h[row]+=num
    for i,at_risk in enumerate(depth,1):
        need=at_risk-(depth[i] if i<len(depth) else 0)
        rest=need-sum(v for row,v in h.items() if len(row)==i)
        if rest<0:
            raise ValueError('cycle capacity')
        h['.'*i]+=rest
    return +h


def counts(hist,grades):
    def events(row):
        return sum(row.count(g) for g in grades)
    n=sum(c*(len(row)-row.count('?')) for row,c in hist.items())
    e=sum(c*events(row) for row,c in hist.items())
    cases=sum(c for row,c in hist.items() if events(row))
    v=sum(c*(events(row)-(len(row)-row.count('?'))*e/n)**2
          for row,c in hist.items())/e**2 if e else None
    return n,e,cases,v


def check_pair(a,b):
    out=[]
    for g in ['mts','m','t','s']:
        n,x,_,u=counts(a,g)
        m,y,_,v=counts(b,g)
        if g=='t':
            pooled=(x+y)/(n+m)
            p=erfc(abs(x/n-y/m)/sqrt(2*pooled*(1-pooled)*(1/n+1/m)))
        else:
            p=erfc(abs(log((x/n)/(y/m)))/sqrt(2*(u+v)))
        out.append(p)
    return out


def search():
    for (a,x,u),(b,y,v) in product(expand(A),expand(B)):
        pm=score(18,40,x,y)
        if not .0075<=pm<.0085:
            continue
        pa=score(24,56,u,v)
        if .0005<=pa<.0015:
            yield a,b,24-a[0]-a[2],56-b[0]-b[2],pm,pa


def summaries():
    from collections import Counter
    groups=Counter()
    for a,b,x,y,_,_ in search():
        groups[x,y]+=1
    for (x,y),num in sorted(groups.items()):
        yield [x,y,num,f'{x*266/(253*y):.6f}',f'{100*(x/253-y/266):.5f}']


if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('affected_reduced affected_standard parameter_pairs observed_risk_ratio difference_pp'.split())
    w.writerows(summaries())
