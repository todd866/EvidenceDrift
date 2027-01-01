"""Reconcile printed group success rates and individual progress rates."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import re
import sys


def possible(x,n):
    # Printed x per thousand, allow either convention at exact half units.
    return range(max(0,(n*(2*x-1)+1999)//2000),min(n,n*(2*x+1)//2000)+1)


def options(rates,denominator,total):
    p,q,r=rates
    for n in range(1,total+1):
        for t in possible(p,n):
            for i in possible(q,n*denominator):
                if i:
                    for j in possible(r,i):
                        yield n,t,i,j


def combine(groups,total):
    # For each possible total number of triad trials, keep the smallest
    # number of successes without any qualifying improvement.
    costs={0:0}
    for group in groups:
        local={}
        for n,t,i,j in group:
            local[n]=min(local.get(n,total+1),max(0,t-j))
        nxt={}
        for count,cost in costs.items():
            for n,extra in local.items():
                if count+n<=total:
                    nxt[count+n]=min(nxt.get(count+n,total+1),cost+extra)
        costs=nxt
    return costs


def lower(p,q,r):
    return max(F(0),1-F(51*(2*q+1)*(2*r+1),2000*(2*p-1)))


def extract(path):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()=='9734941ba2c0626238a42121fb14e7e4c66d8147de8d1262457876f4e6bb6279'
    s=raw.decode().replace('−','-')
    assert 'Observations\t514\t514\t514\t26,214' in s
    lines=[next(x for x in s.splitlines() if phrase in x)
           for phrase in ('CT triads found the optimal solution','Taken together, CT, IT, and NT')]
    pcts=[int(v.replace('.','')) for line in lines for v in re.findall(r'\b(\d{2}\.\d)\b',line)[:3]]
    rows=re.findall(r'^([CIN]T), storage (off|on)\t0\.(\d{3})\t0\.(\d{3})',s,re.M)
    assert len(rows)==len(pcts)==6
    table={k+'_'+v:(p,int(q),int(r)) for p,(k,v,q,r) in zip(pcts,rows)}
    assert list(table)==[x+'_'+y for y in ('off','on') for x in ('CT','IT','NT')]
    model={'IT':(0.,0.,0.,0.)}
    for line in s.splitlines():
        key,*cols=line.split('\t')
        if key in ['CT','NT','CT with storage','IT with storage','NT with storage']:
            model[key]=tuple(float(x.rstrip('*')) for x in cols[:4])
    return table,model


def run(path):
    table,model=extract(path)
    print('condition successes/1000 near/1000 improve/1000 improvements_per_1000_person_rounds missed_success_fraction_floor')
    for key,rates in table.items():
        p,q,r=rates
        print(key,p,q,r,q*r/1000,f'{float(lower(*rates)):.6f}')
    print('storage on minus off: log odds best_error log_unique mean_error')
    for code in ('CT','IT','NT'):
        print(code,*(round(y-x,4) for x,y in zip(model[code],model[code+' with storage'])))
    for den in (51,48):
        groups=[list(options(v,den,514)) for v in table.values()]
        print('person_rounds minimum_missing_trials',den,combine(groups,514)[514])
        print('condition feasible_cell_sizes min_n max_n smallest_missed_fraction')
        for k,key in enumerate(table):
            other=combine(groups[:k]+groups[k+1:],514)
            allowed=[(n,t,j) for n,t,i,j in groups[k] if 514-n in other]
            sizes={n for n,t,j in allowed}
            print(key,len(sizes),min(sizes),max(sizes),
                  f'{float(min(F(max(0,t-j),t) for n,t,j in allowed)):.6f}')


if __name__=='__main__':
    run(Path(sys.argv[1]))
