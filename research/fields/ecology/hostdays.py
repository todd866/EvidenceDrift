"""Wind signs on two legs of a hypothetical historical exchange."""
from datetime import date
from hashlib import sha256
from pathlib import Path
from statistics import mean
import sys
from windweek import DAY,winds,sites

def block(w,t,n):
    return mean(w[t+j*DAY] for j in range(n))

def samples(out,back,years,n,limit=180):
    rows=[]
    for year in years:
        for i in range(7):
            t=date(year,9,1)+i*DAY
            start=t+n*DAY
            candidates=[start+j*DAY for j in range(limit+1)]
            rows.append((year,block(out,t,n),
                         [block(back,s,n) for s in candidates],
                         [back[s-DAY] for s in candidates]))
    return rows

def learn(rows,budget):
    # Midpoint of the earliest highest-scoring seven-delay block.
    width=min(7,budget+1)
    rates=[mean(r[2][j]>0 for r in rows) for j in range(budget+1)]
    left=max(range(budget+2-width),key=lambda j:sum(rates[j:j+width]))
    return left+width//2

def combined(prev,offset,floor):
    return next((j for j in range(offset-3,offset+4) if prev[j]>floor),offset+3)

def decisions(back,prev,limit,offset):
    cue=next((i for i in range(limit+1) if prev[i]>0),limit)
    best=next((i for i in range(limit+1) if back[i]>0),limit)
    return 0,offset,cue,best

def assess(train,test,budget):
    offset=learn(train,budget)
    eligible=[r for r in test if r[1]>0]
    results=[]
    for yr,_,back,prev in eligible:
        idx=decisions(back,prev,budget,offset)
        results.append((yr,idx,[int(back[j]>0) for j in idx]))
    counts=[sum(r[2][i] for r in results) for i in range(4)]
    waits=[mean(r[1][i] for r in results) for i in range(4)]
    years={yr for yr,_,_,_ in test}
    paired=[sum(r[2][2]-r[2][1] for r in results if r[0]==yr) for yr in years]
    return (len(eligible),offset,*counts,round(waits[2],2),
            sum(x>0 for x in paired),sum(x<0 for x in paired))

def run(root):
    row=sites(root/'voy.pdf')[7]
    assert row==('8','-2.75','129.65','01','07','sept','2','N')
    digest=sha256()
    out=winds(root,row,digest)
    print('longitude days maxwait eligible fixedwait immediate calendar cue oracle meanCueWait cueYearsBetter worse')
    central=None
    for lon in ('129.65','129.15','130.15'):
        back=winds(root,('return'+lon,'-1.94',lon,'S'),digest)
        if central is None:
            central=back
        print('same northward component as central',lon,back==central)
        for n in (2,4):
            train=samples(out,back,range(1994,2007),n)
            test=samples(out,back,range(2009,2022),n)
            for budget in (7,30,90,180):
                print(lon,n,budget,*assess(train,test,budget))
    print('central, days threshold eligible, positive return at waits 0 30 60 75 87 90, years with eligible, years with positive pair at 87, min/max leave-one-year share')
    for n in (2,4):
        test=samples(out,central,range(2009,2022),n)
        for floor in (0,1,2):
            valid=[r for r in test if r[1]>floor]
            hits=[sum(r[2][i]>floor for r in valid) for i in [0,30,60,75,87,90]]
            years={r[0] for r in valid}
            good={r[0] for r in valid if r[2][87]>floor}
            loo=[mean(r[2][87]>floor for r in valid if r[0]!=yr) for yr in range(2009,2022)]
            print(n,floor,len(valid),*hits,len(years),len(good),'%.4f %.4f'%(min(loo),max(loo)))
    print('90-day budget, days floor eligible fixed-only combined-only both neither mean combined wait')
    for n in (2,4):
        offset=learn(samples(out,central,range(1994,2007),n),90)
        for floor in (0,1,2):
            pairs=[]
            for _,x,y,z in samples(out,central,range(2009,2022),n):
                if x>floor:
                    j=combined(z,offset,floor)
                    pairs.append((y[offset]>floor,y[j]>floor,j))
            print(n,floor,len(pairs),*[sum((a,b)==case for a,b,_ in pairs)
                  for case in [(1,0),(0,1),(1,1),(0,0)]],round(mean(j for _,_,j in pairs),2))
    print('daily vector digest' ,digest.hexdigest())
if __name__=='__main__':
    run(Path(sys.argv[1]))
