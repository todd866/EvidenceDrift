"""Calendar compatibility of published launch windows. No ocean simulation."""
from datetime import date,timedelta
from collections import Counter
from hashlib import sha256
from pathlib import Path
from statistics import median
import re
import sys
import pymupdf

PIN='05208b22390a955524a4c848e0e1cc4d8ffcf46d94f4b37d7d092917445a0b86'
YEARS=range(1993,2008)


def calendar(path):
    assert sha256(path.read_bytes()).hexdigest()==PIN
    with pymupdf.open(path) as doc:
        parts=re.split(r'Site (\d+)\n',doc[0].get_text())[1:]
    rows=dict(zip(map(int,parts[::2]),parts[1::2]))
    assert len(rows)==17
    out={}
    for site in [1,4,6,8]:
        fields=rows[site].split('0.25')
        info=' '.join(fields[1].split()).replace(', ',',').replace(' ,',',')
        first,month,years,days=re.search(r'(01-07) (mar|sep) (all years|[0-9,]+) (\d+) 4%',info).groups()
        selected=list(YEARS) if years=='all years' else list(map(int,years.split(',')))
        assert sorted(set(selected))==selected and set(selected)<=set(YEARS)
        out[site]=([date(y,3 if month=='mar' else 9,d) for y in selected for d in range(1,8)],int(days))
        print('site',site,first,month,'days',days,'years',*selected)
    return out


def earliest(chain,start,lag):
    # Same departure hour each day. Earlier arrivals may wait without limit.
    t=start
    plan=[]
    for dates,duration in chain:
        launch=next((x for x in dates if x>=t),None)
        if launch is None:
            return None
        plan.append(launch)
        t=launch+timedelta(days=duration+lag)
    return plan,t-timedelta(days=lag)


def bounds(n,eligible,p):
    # p in tenths of one percent, rounded to nearest, endpoints included.
    lo=max(0,(2*p-1)*n-2000*(n-eligible))
    hi=min(2000*eligible,(2*p+1)*n)
    return lo/(2000*n),hi/(2000*n)


def report(sites):
    print("shift site 6 days, same-year counts lag 0 3 7 30")
    for delta in (-7,0,7,14,30):
        windows,n=sites[6]
        shifted=([t+timedelta(days=delta) for t in windows],n)
        route=[sites[4],shifted,sites[8]]
        print(delta,*(sum(earliest(route,t,lag)[1].year==t.year for t in sites[4][0])
                      for lag in (0,3,7,30)))
    for ids in [(4,6,8),(1,4,6,8)]:
        print("route",*ids)
        for tag in ('selected','annual'):
            chain=[sites[k] for k in ids]
            if tag=='annual':
                chain=[([date(y,ds[0].month,d) for y in YEARS for d in range(1,8)],n)
                       for ds,n in chain]
            for lag in (0,1,2,3,4,7,30):
                starts=chain[0][0]
                times=[]
                same=Counter()
                for start in starts:
                    result=earliest(chain,start,lag)
                    if result:
                        plan,end=result
                        times.append((end-start).days)
                        if end.year==start.year:
                            same[start.year]+=1
                print(tag,lag,'starts same-year within365 within730 censored min median',
                      len(starts),sum(same.values()),*(sum(x<=k for x in times) for k in (365,730)),
                      len(starts)-len(times),min(times),median(times))
                if tag=='selected' and ids[0]==4:
                    print('same-year by start year',sorted(same.items()),
                          'eligible and first hit bounds',*(f'{x:.5f}' for x in bounds(len(starts),sum(same.values()),874)))
                    if lag==0:
                        print('earliest plan',*(d.isoformat() for d in earliest(chain,date(1995,3,1),lag)[0]))


if __name__=='__main__':
    report(calendar(Path(sys.argv[1])))
