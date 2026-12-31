"""Aggregate timing of caribou and ringed seal harvest, NWHS section 6.1."""
from statistics import correlation, mean, median
import sys
from itertools import permutations
import pymupdf

STARTS = (137,182,203,227,252,295,317,341,362,385,409)


def line(page,label):
    words = page.get_text('words')
    y, = [a[1] for a in words if a[4]==label]
    entries = [a for a in words if abs(y-a[1])<2 and 204<a[0]<535 and a[4]!='±']
    def number(w):
        return int(w[4].replace(',','').rstrip('*'))
    result = [0]*12
    for a in entries[:-1]:
        t = (a[2]-231.5)/24.5
        m = round(t)
        assert 0<=m<12 and abs(t-m)<.24 and not result[m], (page.number,label,t)
        result[m] = number(a)
    assert 518<entries[-1][2]<541
    return result+[number(entries[-1])]


def read(doc,start):
    data = []
    for year in range(5):
        i = start+3*year
        j = i if i==374 else i+1
        k = j+1
        for p,title in [(i,'Monthly harvest estimates'),(j,'Monthly hunter response'),
                        (k,'Number of hunters harvesting each species')]:
            assert title+' Year '+str(year+1) in ' '.join(doc[p].get_text().split()),p
        a,b = [line(doc[i],s) for s in ('Tuktut','Natiinat')]
        x,y = [line(doc[k],s) for s in ('Tuktut','Natiinat')]
        n = line(doc[j],'Harvested')
        assert len(n)==13
        for m in range(13):
            assert max(x[m],y[m])<=n[m],(start,year,m,x[m],y[m],n[m])
        data.append((a,b,x,y,n))
    return list(zip(*data))


def months(rows):
    return [v for row in rows for v in row[:12]]


def anomalies(rows):
    return [5*r[i]-sum(t[i] for t in rows) for r in rows for i in range(12)]


def stats(a,b):
    def seasonal(r):
        return [sum(col) for col in list(zip(*r))[:12]]
    return (correlation(seasonal(a),seasonal(b)),
            correlation(anomalies(a),anomalies(b)),
            correlation([r[12] for r in a],[r[12] for r in b]))


def joint(a,b):
    x,y = anomalies(a),anomalies(b)
    low = [i for i,v in enumerate(x) if v<0]
    hits = sum(y[i]>0 for i in low)
    rotations = [sum(y[(i+12*j)%60]>0 for i in low) for j in range(5)]
    return len(low),hits,sum(rotations)


def overlap(x,y,n):
    assert max(x,y)<=n
    return max(0,x+y-n),min(x,y)


def reassign(pairs):
    # Keep the entire region together and the months inside each year together.
    profiles = [(anomalies(a),anomalies(b)) for a,b in pairs]
    for order in permutations(range(5)):
        yield sum(x[i]<0 and y[12*order[i//12]+i%12]>0
                  for x,y in profiles for i in range(60))


def main(doc):
    records = [read(doc,i) for i in STARTS]
    for a,b,x,y,n in records:
        for t,h in [(a,x),(b,y)]:
            for r,s in zip(t,h):
                assert sum(r[:12])==r[12] and all(bool(c)==bool(d) for c,d in zip(r,s))
    for label,idx in [('estimated harvest',0),('successful hunters',2)]:
        print(label,'season, monthly anomaly, annual')
        pairs = [(r[idx],r[idx+1]) for r in records]
        values = [stats(a,b) for a,b in pairs]
        for col in zip(*values):
            print('negative',sum(x<0 for x in col),'median/min/max',
                  *(round(f(col),3) for f in (median,min,max)))
        print('below caribou, above seal among these, expected above under year shifts',
              *(sum(c)/d for c,d in zip(zip(*(joint(a,b) for a,b in pairs)),[1,1,5])))
        counts = list(reassign(pairs))
        assert mean(counts)==sum(joint(a,b)[2] for a,b in pairs)/5
        print('Year assignments min/mean/max, at least observed',
              min(counts),mean(counts),max(counts),sum(c>=counts[0] for c in counts))
        differences = [5*h-s for l,h,s in (joint(a,b) for a,b in pairs)]
        print('Excess leaving one area out min/max',
              (sum(differences)-max(differences))/5,(sum(differences)-min(differences))/5)
        print('Negative seasonal but positive annual',
              sum(s<0 and t>0 for s,_,t in values))
    pairs = [(r[0],r[3]) for r in records]
    counts = list(reassign(pairs))
    print('Low caribou estimates and high seal hunter counts, observed and shift mean',counts[0],mean(counts))
    # A hunter counted in both lists in some month must also be on both annual lists.
    cross = []
    for _,_,x,y,n in records:
        for u,v,w in zip(x,y,n):
            low,high = overlap(u[12],v[12],w[12])
            bounds = [overlap(*a) for a in list(zip(u,v,w))[:12]]
            floor = max(low,max(a for a,b in bounds))
            assert floor<=high
            cross.append((floor,max(0,floor-sum(b for a,b in bounds))))
    print('Annual overlap floor using months, necessarily separate months',
          *(sum(col) for col in zip(*cross)))
    for label,fn in [('monthly',months),('annual',lambda z:[r[12] for r in z])]:
        cases = [v for _,_,x,y,n in records for v in zip(fn(x),fn(y),fn(n))]
        box = [overlap(*v) for v in cases]
        print(label,'both possible, forced, min/max both, caribou, seal, any',
              sum(b>0 for a,b in box),sum(a>0 for a,b in box),
              *(sum(col) for col in zip(*box)),*(sum(col) for col in zip(*cases)))


if __name__=='__main__':
    with pymupdf.open(sys.argv[1]) as doc:
        main(doc)
