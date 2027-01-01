"""R survival colon mirror. Participant-level linkage, aggregate output only."""
from collections import defaultdict
from hashlib import sha256
from math import sqrt
from statistics import mean, variance
from urllib.request import urlopen
import csv

url = "https://vincentarelbundock.github.io/Rdatasets/csv/survival/colon.csv"
raw = urlopen(url, timeout=45).read()
if sha256(raw).hexdigest() != "6f3472a64f696e3195daa198f054180c3e4c66408f7fb8c548c6f4c7b8f898ee":
    raise ValueError("recheck mirror version")
people = defaultdict(dict)
for row in csv.DictReader(raw.decode().splitlines()):
    person = people[row["id"]]
    assert row["etype"] not in person
    person[row["etype"]] = row
arms = defaultdict(list)
for person in people.values():
    assert set(person) == {"1","2"}
    a,b = person["1"],person["2"]
    assert a["rx"] == b["rx"]
    t,s,u,z = (int(r[k]) for r in (a,b) for k in ("time","status"))
    assert 0 <= t <= u and s in (0,1) and z in (0,1)
    assert s or t == u
    arms[a["rx"]].append((t,s,u,z))
assert {k:len(v) for k,v in arms.items()} == {"Lev+5FU":304, "Obs":315, "Lev":310}


def time_budget(row,h):
    t,s,u,z = row
    free = min(t,h)
    after = min(u,h)-free
    unknown = max(h-u,0)*(1-z)
    dead = max(h-u,0)*z
    assert free+after+unknown+dead == h
    return free,after,unknown,dead



a,b = [[time_budget(r,1825) for r in arms[name]] for name in ("Lev+5FU","Obs")]
den = len(a)*len(b)
offset = len(b)*sum(r[0] for r in a)-len(a)*sum(r[0]+r[2] for r in b)
def masses(x,y):
    c = defaultdict(int)
    for rows, factor in ((x,len(y)),(y,-len(x))):
        for start,after,_,_ in rows:
            if after:
                c[start] += factor*after
    return sorted(c.items())

days = masses(a,b)

from fractions import Fraction as F
from random import Random
from bisect import bisect_right


def switches(points,k):
    # Each state stores the lowest cost and switch midpoints (doubled).
    states = {(0,j):(0,()) for j in (0,1)}
    prev = 0
    for t,m in points:
        new = {}
        for (used,last),(cost,cuts) in states.items():
            for w in (0,1):
                change = w != last
                if used+change > k or (not prev and change):
                    continue
                key = used+change,w
                candidate = cost+w*m, cuts+((prev+t,) if change else ())
                if key not in new or candidate < new[key]:
                    new[key] = candidate
        prev,states = t,new
    cost,count,cuts,last = min((v,j,c,w) for (j,w),(v,c) in states.items())
    def rule(t):
        return (last+count+bisect_right(cuts,2*t))%2
    assert sum(m*rule(t) for t,m in points)==cost
    return cost,rule


def penalty(points,k):
    # Independent check via optimal segmentation into constant intervals.
    prefix=[0]
    for _,m in points:
        prefix.append(prefix[-1]+m)
    costs=[min(0,p) for p in prefix]
    for _ in range(k):
        costs=[min(costs[j]+min(0,p-prefix[j]) for j in range(i+1))
               for i,p in enumerate(prefix)]
    return costs[-1]


for k in (0,1,10,20,37,38):
    value = offset+switches(days,k)[0]
    if k in (37,38):
        assert value == offset+penalty(days,k)
    print("switches",k,value,value/den)


def smooth(points,rate):
    # Candidate grid is only a way of finding a witness. Verify a matching
    # lower bound on arbitrary bounded real weights below.
    p,q = rate.numerator,rate.denominator
    grid = sorted({z for j in range(q//p+1) for z in (p*j,q-p*j)})
    costs = {v:(0,()) for v in grid}
    prev = 0
    for t,m in points:
        costs = {v:min((c+m*v,path+(v,)) for u,(c,path) in costs.items()
                       if abs(v-u)<=p*(t-prev)) for v in grid}
        prev = t
    cost,path = min(costs.values())
    assert all(0<=v<=q for v in path)
    # Find integer edge multipliers by propagating admissible intervals.
    intervals = [(0,0)]
    inf = 1+sum(abs(m) for t,m in points)
    for j,(t,m) in enumerate(points):
        lo,hi = intervals[-1]
        lo,hi = lo-m,hi-m
        if path[j]==0:hi=inf
        if path[j]==q:lo=-inf
        if j==len(points)-1:
            lo,hi=max(lo,0),min(hi,0)
        else:
            limit = p*(points[j+1][0]-t)
            diff = path[j+1]-path[j]
            assert abs(diff)<=limit
            if diff != limit:lo=max(lo,0)
            if diff != -limit:hi=min(hi,0)
        assert lo<=hi
        intervals.append((lo,hi))
    edges=[0]*(len(points)+1)
    for j in reversed(range(len(points))):
        lo,hi=intervals[j]
        edges[j]=min(hi,max(lo,points[j][1]+edges[j+1]))
    assert edges[0]==edges[-1]==0
    # c.w = residual.w + sum edge_j * (w_j - w_{j-1}).
    intercept=offset+sum(min(0,m-edges[j]+edges[j+1]) for j,(_,m) in enumerate(points))
    slope=sum(abs(edges[j])*(points[j][0]-points[j-1][0]) for j in range(1,len(points)))
    assert intercept*q-slope*p==offset*q+cost
    assert sum(m*v for (_,m),v in zip(points,path))==cost
    return intercept,slope,(intercept-slope*rate)/den


for rate in (F(1,30),F(1,10),F(1,6),F(2964575,17474754),F(1,5),F(1)):
    base,slope,value = smooth(days,rate)
    print("rate",rate,base,slope,float(value))

def heldout(seed,k):
    rng=Random(seed)
    split=[]
    for rows in (a,b):
        idx=list(range(len(rows)))
        rng.shuffle(idx)
        split.append([set(idx[j::5]) for j in range(5)])
    total=offset
    for j in range(5):
        train=[[row for i,row in enumerate(rows) if i not in fold[j]]
               for rows,fold in zip((a,b),split)]
        _,rule=switches(masses(*train),k)
        for rows,fold,factor in ((a,split[0],len(b)),(b,split[1],-len(a))):
            total+=factor*sum(rows[i][1]*rule(rows[i][0]) for i in fold[j])
    return total/den


tests=[heldout(seed,38) for seed in range(20)]
print("held-out min mean max",min(tests),mean(tests),max(tests))
