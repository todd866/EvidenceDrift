"""Within-study comparisons only. Read publisher workbook through griselda.py."""
from griselda import groups,rows
from fractions import Fraction as F
from itertools import combinations
from scipy.stats import fisher_exact
from math import sqrt
from collections import Counter

def drug(x):
    return x[2].strip().lower().split()[0]

def binary(x):
    return all(isinstance(x[k],(int,float)) and 0<=x[k]<=x[3] for k in (4,6))

def reported(x):
    return x[5]==x[7]==0 and all(float(x[k]).is_integer() for k in (3,4,6))

def aligned(x):
    return (x[9],x[10]) in {(prefix+' on '+scale,end)
        for prefix in ('>50%','>=50%') for scale,end in
        [('HAMD','HAMD=<7or8'),('HAMD','HAMD=<6'),('MADRS','MADRS<=10or11or12')]}

def diff(x,y,k):
    return F(str(x[k]))/x[3]-F(str(y[k]))/y[3]

def variance(x,maximum):
    n,a,b=x[3],x[4],x[6]
    joint=max(0,a+b-n) if maximum else min(a,b)
    return (a+b-2*joint-(a-b)**2/n)/(n*(n-1))

def fisher(x,y,k):
    return fisher_exact([[x[k],x[3]-x[k]],[y[k],y[3]-y[k]]],alternative='greater').pvalue

def scan():
    for g in groups.values():
        for i,j in combinations(sorted(i for ids in g.values() for i in ids),2):
            x,y=rows[i],rows[j]
            if drug(x)==drug(y): continue
            control='placebo' in (drug(x),drug(y))
            r=dict(i=i,j=j,id=x[0],control=control,ok=binary(x) and binary(y))
            if not r['ok']:
                yield r
                continue
            a,b=diff(x,y,4),diff(x,y,6)
            flip=a*b<0
            r.update(flip=flip,tie=a*b==0,large=flip and min(abs(a),abs(b))>=F(1,20),
                a=float(a),b=float(b),imputed=1 in (x[5],x[7],y[5],y[7]),
                clean=reported(x) and reported(y),aligned=aligned(x) and x[9:11]==y[9:11] and x[15]==y[15] and isinstance(x[15],(float,int)))
            if r['clean']:
                # Either of two directions. Each requires BOTH directional effects.
                p=1.
                if flip:
                    u,v=(x,y) if a>0 else (y,x)
                    p=min(1.,2*max(fisher(u,v,4),fisher(v,u,6)))
                r['p']=p
                for maximum in (True,False):
                    se=sqrt(variance(x,maximum)+variance(y,maximum))
                    r[maximum]=abs(float(a-b))>1.96*se
            yield r

def summary(rs):
    ok=[r for r in rs if r['ok']]
    rev=[r for r in ok if r['flip']]
    return (len(rs),len(ok),len({r['id'] for r in ok}),len(rev),len({r['id'] for r in rev}),
            sum(r['large'] for r in rev),sum(r['tie'] for r in ok))

if __name__=='__main__':
    allrows=list(scan())
    for control in (False,True):
        rs=[r for r in allrows if r['control']==control]
        print('placebo?',control,summary(rs))
        for key in ('clean','imputed'):
            subset=[r for r in rs if r['ok'] and r[key]]
            print(key,summary(subset))
        clean=[r for r in rs if r['ok'] and r['clean']]
        print('aligned',summary([r for r in clean if r['aligned']]))
        print('2 arms',summary([r for r in clean if len(groups[r['id']])==2 and sum(map(len,groups[r['id']].values()))==2]))
        rev=[r for r in clean if r['flip']]
        print('difference',sum(r[False] for r in rev),sum(r[True] for r in rev))
        print('smallest p',sorted((r['p'],r['i'],r['j'],round(r['a'],3),round(r['b'],3)) for r in rev)[:3])
