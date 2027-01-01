"""Exact counts of possible time-ordered exchanges on model shores."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb,prod
from pathlib import Path
import sys
import numpy as np
from temarafamilies import H,SITES,grid,levels,paths,ocean,ndi,inventory


def maximal(codes):
    codes = set(int(c) for c in codes if int(c).bit_count()>=2)
    return tuple(sorted(c for c in codes if not any(c!=d and c&d==c for d in codes)))


def spread(current,meetings):
    result = current
    for m in meetings:
        if current&m:
            result |= m
    return result


@lru_cache(None)
def advance(state,attend,grounds):
    forward,back,links = state
    meetings = maximal(g&attend for g in grounds)
    out = spread(forward,meetings)
    # A reply is available at D immediately and can go back with the visitor.
    # It cannot move to another beach until the next opportunity.
    reply = spread(back,meetings)
    for m in meetings:
        if m&8 and m&forward:
            reply |= m
    return out,reply,links|sum(1<<m for m in meetings)


def counts(orders,allowed,visits):
    # Each bit of allowed[i] is a usable window for camp i.
    dp = {(tuple(visits),(1,0,0)):1}
    for t,grounds in enumerate(orders):
        new = defaultdict(int)
        for (left,state),n in dp.items():
            options = []
            for rem,mask in zip(left,allowed):
                future = (mask>>(t+1)).bit_count()
                options.append([b for b in (0,1) if b<=((mask>>t)&1) and 0<=rem-b<=future])
            for take in product(*options):
                active = sum(b<<i for i,b in enumerate(take))
                key = tuple(a-b for a,b in zip(left,take)),advance(state,active,grounds)
                new[key] += n
        dp = new
    total = sum(dp.values())
    assert total==prod(comb(a.bit_count(),k) for a,k in zip(allowed,visits))
    linked = arrived = answered = 0
    for (_, (out,reply,links)),n in dp.items():
        seen = 1
        for _ in range(3):
            seen = spread(seen,[m for m in range(16) if links&(1<<m)])
        linked += n*bool(seen&8)
        arrived += n*bool(out&8)
        answered += n*bool(reply&1)
    assert answered<=arrived<=linked<=total
    return total,linked,arrived,answered


def report(path):
    archived = inventory(path)
    local = np.array([SITES[0],SITES[1],H,SITES[2]])
    for factor in [1,2]:
        z,s,_ = grid(path,factor)
        for name,loc in [('papers',local),('inventory',archived)]:
            sites = (loc-[34.5,-7.5])*[-1,1]*240/factor-.5
            catalog = defaultdict(list)
            for age in range(95,106):
                h = levels(path)[age][0]
                dry = z>h
                shore = dry & (ndi.distance_transform_edt(~ocean(z,h),sampling=s)<=1)
                d,_ = paths(dry,s,sites)
                catalog[maximal(np.array([1,2,4,8])@(d[:,shore]<=5))].append(age)
            print(factor*15,name,dict(catalog))
    print("grounds, visits, calendar, total schedules, unordered link, arrival, reply")
    for grounds in [(7,12),(7,14),(3,6,12)]:
        for v in [(2,2,2,2),(2,2,3,2),(2,2,4,2),(2,3,3,2)]:
            for tag,masks in [('open',[255]*4),('shared',[15]*4),
                              ('early_C',[15,255,255,240]),('late_C',[240,255,255,15])]:
                print(grounds,v,tag,*counts([grounds]*8,masks,v))
        if len(grounds)!=2:
            continue
        for tag,agenda in [('south_first',[0]*4+[1]*4),('north_first',[1]*4+[0]*4),
                           ('alternate',[0,1]*4)]:
            print(grounds,tag,*counts([(grounds[i],) for i in agenda],[255]*4,[2]*4))


if __name__=="__main__":
    report(Path(sys.argv[1]))
