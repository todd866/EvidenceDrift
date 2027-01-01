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


for h in (365,1095,1825):
    budgets = {k:[time_budget(r,h) for r in v] for k,v in arms.items()}
    for k,v in budgets.items():
        print(h,k,"free, after, unknown, dead",list(map(sum,zip(*v))),
              "censored before horizon",sum(r[2]>0 for r in v))
    a,b = budgets["Lev+5FU"], budgets["Obs"]
    def gap(j):
        return mean(r[j] for r in a)-mean(r[j] for r in b)
    print("observed differences",gap(0),gap(1),gap(0)+gap(1))
    for w in (0,0.5,1):
        limits = []
        for worst in (True,False):
            def values(rows,fill):
                return [free+w*after+fill*unknown for free,after,unknown,_ in rows]
            x,y = values(a,int(not worst)),values(b,int(worst))
            diff = mean(x)-mean(y)
            se = sqrt(variance(x)/len(x)+variance(y)/len(y))
            limits.append((diff,diff+(-1 if worst else 1)*1.96*se))
        print("weight",w,"lower, upper and outer normal endpoints",
              [round(v,3) for v in (*map(lambda x:x[0],limits),*map(lambda x:x[1],limits))])
    if h == 365:
        print("break-even",gap(0)/-gap(1))
    if h == 1825:
        assert list(map(sum,zip(*a))) == [394274,45198,1348,113980]
        assert list(map(sum,zip(*b))) == [336616,83934,1437,152888]
        print("unrestricted individual weights, lower",gap(0)-mean(r[1]+r[2] for r in b))

        # A common weight may vary with day since study entry.
        def occupancy(budget):
            delta = [0]*(h+1)
            for free,after,_,_ in budget:
                delta[free] += 1
                delta[free+after] -= 1
            from itertools import accumulate
            return list(accumulate(delta))[:-1]
        daily = [315*x-304*y for x,y in zip(occupancy(a),occupancy(b))]
        assert sum(daily)==45198*315-83934*304
        print("positive days, positive mass, negative mass",sum(v>0 for v in daily),
              sum(max(0,v) for v in daily), sum(min(0,v) for v in daily))
        print("entry clock lower",gap(0)+sum(min(0,v) for v in daily)/(304*315)
              -mean(r[2] for r in b))
        # Alternatively index days since each individual's recurrence.
        duration = [315*sum(r[1]>j for r in a)-304*sum(r[1]>j for r in b) for j in range(h)]
        assert sum(duration)==sum(daily)
        print("recurrence clock negative mass",sum(min(0,v) for v in duration))
        print("recurrence clock lower",gap(0)+sum(min(0,v) for v in duration)/(304*315)
              -mean(r[2] for r in b))

        # Joint clocks: k-day bins on both axes. Compute overlap lengths
        # by splitting each observed interval at the next boundary.
        def grid(width):
            cells = defaultdict(int)
            for rows, factor in ((a,315),(b,-304)):
                for free,after,_,_ in rows:
                    j = 0
                    while j < after:
                        day = free+j
                        length = min(after-j,width-day%width,width-j%width)
                        cells[day//width,j//width] += factor*length
                        j += length
            assert sum(cells.values()) == sum(daily)
            low = sum(min(0,v) for v in cells.values())
            return len(cells), low, (315*394274-304*(336616+1437)+low)/(304*315)

        for width in (1825,365,180,90,45,15,5,1):
            print("joint bin, occupied, negative mass, lower",width,*grid(width))

        # Choose weights using other participants only. A tie gives weight 1/2.
        # On a one-day grid, two trajectories can share a cell only if their
        # recurrence day matches. Split intervals only where a trajectory ends.
        from random import Random
        def crossfit(seed):
            rng = Random(seed)
            folds = []
            for rows in (a,b):
                indices = list(range(len(rows)))
                rng.shuffle(indices)
                folds.append([indices[j::5] for j in range(5)])
            totals = [0,0]
            for j in range(5):
                held = [set(f[j]) for f in folds]
                training = defaultdict(list)
                n,m = len(a)-len(held[0]),len(b)-len(held[1])
                for k,(rows,factor) in enumerate(((a,m),(b,-n))):
                    for i,(free,after,_,_) in enumerate(rows):
                        if after and i not in held[k]:
                            training[free].append((after,factor))
                for k,rows in enumerate((a,b)):
                    for i in held[k]:
                        free,after,_,_ = rows[i]
                        matches = training[free]
                        cuts = sorted({0,after}|{end for end,_ in matches if end<after})
                        for left,right in zip(cuts,cuts[1:]):
                            mass = sum(v for end,v in matches if end>left)
                            totals[k] += (right-left)*(1 if mass<0 else 0 if mass>0 else .5)
            return gap(0)+totals[0]/len(a)-totals[1]/len(b)-mean(r[2] for r in b)

        results = [crossfit(seed) for seed in range(100)]
        print("5-fold test, min/mean/max",min(results),mean(results),max(results))
        print("shared recurrence days",len({r[0] for r in a if r[1]} &
                                           {r[0] for r in b if r[1]}))
