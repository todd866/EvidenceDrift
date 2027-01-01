"""Historical sensitivity analysis. No current, vessel or landfall model."""
import calendar
from datetime import date,timedelta
from hashlib import sha256
import json
from math import hypot
from pathlib import Path
import re
from statistics import mean
import subprocess
import sys
import pymupdf

DAY=timedelta(days=1)
BASE='https://power.larc.nasa.gov/api/temporal/daily/point?parameters=U10M,V10M&community=RE'
def sites(pdf):
    assert sha256(pdf.read_bytes()).hexdigest()=='05208b22390a955524a4c848e0e1cc4d8ffcf46d94f4b37d7d092917445a0b86'
    with pymupdf.open(pdf) as doc:
        table=' '.join(doc[0].get_text().split())
    rows=re.findall(r'Site (\d+) ([-.\d]+) ([.\d]+) all months all years 4 4% (\d+)-(\d+) (\w+) all years (\d+) 4% 0.25 ([NESW]+)',table)
    assert [int(r[0]) for r in rows]==list(range(1,18))
    return rows

def project(u,v,h):
    x=('E' in h)-('W' in h)
    y=('N' in h)-('S' in h)
    return (u*x+v*y)/hypot(x,y)

def winds(root,row,digest):
    i,lat,lon,*_,h=row
    f=root/f'w{i}.json'
    if not f.exists():
        url=f'{BASE}&longitude={lon}&latitude={lat}&start=19930101&end=20221231&format=JSON'
        subprocess.run(['curl','-fsSL','--retry','3',url,'-o',str(f)],check=True)
    obj=json.loads(f.read_text())
    assert obj['geometry']['coordinates'][:2]==[float(lon),float(lat)]
    assert obj['header']['sources']==['MERRA2'] and obj['header']['time_standard']=='LST'
    p=obj['properties']['parameter']
    assert p['U10M'].keys()==p['V10M'].keys()
    assert len(p['U10M'])==(date(2023,1,1)-date(1993,1,1)).days
    d={}
    for k in sorted(p['U10M']):
        u,v=p['U10M'][k],p['V10M'][k]
        assert max(abs(u),abs(v))<100
        digest.update(f'{i} {k} {u:.5f} {v:.5f}\n'.encode())
        d[date.fromisoformat(k)]=project(u,v,h)
    return d

def pick(previous):
    return next((i for i,x in enumerate(previous) if x>0),len(previous)-1)

def compare(w,years,m,lo,hi,n):
    scores=[]
    choices=[]
    for yr in years:
        dates=[date(yr,1,1)+i*DAY for i in range(365+calendar.isleap(yr))]
        y=[sum(w[t+j*DAY] for j in range(n))/n for t in dates]
        month=[s for t,s in zip(dates,y) if t.month==m]
        week=month[lo-1:hi]
        prev=[w[date(yr,m,j)-DAY] for j in range(lo,hi+1)]
        choices.append(pick(prev))
        season=mean(s for t,s in zip(dates,y) if (t.month-m)%12 in (11,0,1))
        scores.append((mean(y),mean(month),mean(week),week[0],week[choices[-1]],max(week),season,week))
    result=[]
    for i,(*cols,week) in enumerate(scores):
        # Same distribution of dates chosen in the other years.
        placebo=mean(week[k] for j,k in enumerate(choices) if j!=i)
        result.append(cols[:6]+[placebo,choices[i],cols[6]])
    return result

def averages(rows):
    return list(map(mean,zip(*rows)))

def show(row):
    return ' '.join('%.4f'%x for x in row)

def run(root):
    digest=sha256()
    data=[(row,winds(root,row,digest)) for row in sites(root/'voy.pdf')]
    print('daily vector digest',digest.hexdigest())
    print('site annual month window first cue hindsight shuffled wait season')
    for start in [1994,2009]:
        for n in (2,4):
            groups=[]
            for row,w in data:
                i,_,_,lo,hi,month,_,_=row
                m=list(calendar.month_abbr).index(month[:3].title())
                g=compare(w,range(start,start+13),m,int(lo),int(hi),n)
                groups.append(g)
                if start==2009 and n==2 or i=='8':
                    print(start,n,i,show(averages(g)))
            print(start,n,'average',show(averages([averages(g) for g in groups])))
            for a,b in [(2,0),(2,8),(2,1),(4,3),(4,6)]:
                diffs=[averages(g)[a]-averages(g)[b] for g in groups]
                yrs=[mean(x[a]-x[b] for x in year) for year in zip(*groups)]
                print(a,b,'delta %.4f'%mean(diffs),'sites+',sum(x>0 for x in diffs),
                      'years+',sum(x>0 for x in yrs),'omit site range',
                      show([min((sum(diffs)-v)/16 for v in diffs),max((sum(diffs)-v)/16 for v in diffs)]))
if __name__=='__main__':
    run(Path(sys.argv[1]))
