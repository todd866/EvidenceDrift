"""Counterfactual pairing of reporting areas. No actual links inferred."""
from itertools import combinations
from functools import lru_cache
from statistics import mean
import sys
import pymupdf
from harvest import read, STARTS


@lru_cache(None)
def pairings(items):
    if not items:
        return ((),)
    a,*others = items
    return tuple(((a,b),)+tail for b in others
                 for tail in pairings(tuple(i for i in others if i!=b)))


def links(changes,den):
    # Positive entries are above the local mean in both species.
    low = [i for i,(a,b) in enumerate(changes) if max(a,b)<0]
    high = [i for i,(a,b) in enumerate(changes) if min(a,b)>0]
    return len(low),{(i,j) for i in low for j in high if all(
        y>=-den*x for x,y in zip(changes[i],changes[j]))}


def capacity(edges):
    # Maximum one-to-one pairing with unrestricted choice this month.
    used = {}
    def admit(i,seen):
        for a,b in sorted(edges):
            if a!=i or b in seen:
                continue
            seen.add(b)
            if b not in used or admit(used[b],seen):
                used[b]=i
                return True
        return False
    return sum(admit(i,set()) for i in sorted({i for i,j in edges}))


def schedule(records,base,years,den):
    for year in years:
        for m in range(12):
            changes = [tuple(len(base)*r[year][m]-sum(r[t][m] for t in base)
                             for r in area[:2]) for area in records]
            yield links(changes,den)


def compare(records,den,base,years):
    n = len(records)
    plans = pairings(tuple(range(n+n%2)))
    months = list(schedule(records,base,years,den))
    counts = {}
    for _,edges in months:
        for a,b in edges:
            key = min(a,b),max(a,b)
            counts[key] = counts.get(key,0)+1
    scores = [sum(counts.get(edge,0) for edge in plan) for plan in plans]
    totals = (sum(x for x,e in months),sum(len({a for a,b in e}) for x,e in months),
              sum(capacity(e) for x,e in months))
    return totals,scores


def balance(changes):
    # Pool each species separately. Count animal equivalents without combining species.
    results = []
    for c in zip(*changes):
        deficit = -sum(min(0,x) for x in c)
        extra = sum(max(0,x) for x in c)
        results.append((deficit,min(deficit,extra)))
    return results


def shifts(records):
    # All choices of one observed year per area, evaluated by convolution.
    n = len(records)
    expected = 0
    actual = 0
    pooled = []
    for m in range(12):
        counts = {(0,0):1}
        years = [[tuple(5*r[y][m]-sum(row[m] for row in r) for r in site[:2])
                  for site in records] for y in range(5)]
        for area in zip(*years):
            nxt = {}
            for a,b in area:
                for (i,j),v in counts.items():
                    key = (i+int(max(a,b)<0),j+int(min(a,b)>0))
                    nxt[key] = nxt.get(key,0)+v
            counts = nxt
        assert sum(counts.values())==5**n
        expected += 5*sum(min(i,j)*v for (i,j),v in counts.items())
        for changes in years:
            actual += capacity(links(changes,0)[1])
            pooled.append(balance(changes))
    return actual,expected,5**n,pooled


def carry(series,months):
    # FIFO. A unit can be kept for at most "months" further periods.
    store = []
    used = 0
    for i,net in enumerate(series):
        store = [(t,q) for t,q in store if t+months>=i]
        need = max(0,-net)
        while need and store:
            t,q = store.pop(0)
            take = min(need,q)
            used += take
            need -= take
            if q>take:
                store.insert(0,(t,q-take))
        if net>0:
            store.append((i,net))
    return used


def stores(records,j,holdout=False):
    from harvest import anomalies
    local = [anomalies(r[j]) for r in records]
    if holdout:
        local = [[3*r[y][m]-sum(row[m] for row in r[:3]) for y in (3,4) for m in range(12)]
                 for r in (site[j] for site in records)]
    combined = list(map(sum,zip(*local)))
    deficit = -sum(min(0,x) for row in local for x in row)
    print("Total positive divided by negative",round(sum(max(0,x) for row in local for x in row)/deficit,4))
    immediate = deficit+sum(min(0,x) for x in combined)
    for lag in (0,1,3,6,12):
        home = sum(carry(row,lag) for row in local)
        joint = immediate+carry(combined,lag)
        print('months, local and pooled',lag,round(home/deficit,3),round(joint/deficit,3))


def split_ratios(records,j):
    for held in combinations(range(5),2):
        changes = [3*r[y][m]-sum(r[t][m] for t in range(5) if t not in held)
                   for r in (site[j] for site in records) for y in held for m in range(12)]
        yield sum(max(0,x) for x in changes),-sum(min(0,x) for x in changes)


def report(records,den):
    full,scores = compare(records,den,range(5),range(5))
    print('factor',den,'joint lows, eligible, monthly maximum',*full,
          'fixed mean/best',round(mean(scores),2),max(scores))
    base = range(3)
    _,train = compare(records,den,base,base)
    test,after = compare(records,den,base,range(3,5))
    best = max(train)
    held = [s for t,s in zip(train,after) if t==best]
    print('first three best, ties',best,len(held),'last two',*test,
          'fixed mean/best',round(mean(after),2),max(after),
          'trained min/mean/max',min(held),round(mean(held),2),max(held))


if __name__=='__main__':
    with pymupdf.open(sys.argv[1]) as doc:
        data = [read(doc,i) for i in STARTS]
    for sample in [data,[r for i,r in zip(STARTS,data) if i!=385]]:
        print('Areas',len(sample))
        actual,numer,denom,pooled = shifts(sample)
        print('Flexible sign-only, synchronous vs independent years',actual,round(numer/denom,2))
        for species in zip(*pooled):
            deficit,possible = map(sum,zip(*species))
            print('Pooling all negative departures, deficit and replaceable in fifths',
                  deficit,possible,round(possible/deficit,3))
        for j in (0,1):
            splits = list(split_ratios(sample,j))
            print("Positive, negative in thirds (last two)",splits[-1],
                  "all ten splits ratios",[round(a/b,3) for a,b in splits])
            stores(sample,j)
            print("Storage with last two years only and earlier benchmark")
            stores(sample,j,True)
        for factor in [0,1,4]:
            report(sample,factor)
