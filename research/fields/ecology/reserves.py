"""Finite stores across the boundary between the first three and last two years."""
from collections import defaultdict
import sys
import pymupdf
from harvest import read, STARTS, months


def deviations(series,seasonal):
    # Units of 1/36 animal, so either benchmark is exact.
    assert len(series)==60
    total = sum(series[:36])
    targets = [sum(series[m:36:12])*12 if seasonal else total for m in range(12)]
    return [36*x-targets[i%12] for i,x in enumerate(series)]


def monthsupply(rows,pooled):
    return [list(map(sum,zip(*rows)))] if pooled else rows


def account(stream,lag,start=0,opening=None):
    stock = defaultdict(int,opening or {})
    missed = expired = used = 0
    for i,x in enumerate(stream,start):
        for t in sorted(list(stock)):
            if i-t>lag:
                expired += stock.pop(t)
        if x>0:
            stock[i] += x
        elif x<0:
            demand = -x
            for t in sorted(list(stock)):
                draw = min(stock[t],demand)
                stock[t] -= draw
                used += draw
                demand -= draw
                if stock[t]==0:
                    del stock[t]
                if not demand:
                    break
            missed += demand
    return missed,expired,used,dict(stock)


def evaluate(rows,lag,early,late):
    # Local stores may be united, but a common store cannot silently be split.
    assert not early or late
    opening = []
    before = 0
    for row in monthsupply(rows,early):
        miss,expired,_,stock = account(row[:36],lag)
        assert sum(row[:36])==0 and miss==expired+sum(stock.values())
        before += miss
        opening.append({t:q for t,q in stock.items() if 36-t<=lag})
    if late:
        merged = defaultdict(int)
        for store in opening:
            for t,q in store.items():
                merged[t] += q
        opening = [merged]
    fresh = sum(sum(store.values()) for store in opening)
    empty = after = 0
    for row,stock in zip(monthsupply(rows,late),opening,strict=True):
        empty += account(row[36:],lag,36)[0]
        after += account(row[36:],lag,36,stock)[0]
    assert 0<=empty-after<=fresh
    return before,fresh,empty,after


def report(rows):
    for period in (slice(36),slice(36,None)):
        print('Local deficits, positive amounts (36ths)',
              sum(max(0,-x) for row in rows for x in row[period]),
              sum(max(0,x) for row in rows for x in row[period]))
    gap = sum(max(0,-x) for row in rows for x in row[36:])
    print('months, early pooling, late pooling, early missed, usable stock, late missed empty/continuous (36ths), late % covered empty/continuous')
    for lag in (1,3,6,12,24,60):
        for early,late in [(0,0),(0,1),(1,1)]:
            v = evaluate(rows,lag,early,late)
            print(lag,early,late,*v,*(round(100*(gap-x)/gap,2) for x in v[2:]))


if __name__=='__main__':
    with pymupdf.open(sys.argv[1]) as doc:
        data = [read(doc,i) for i in STARTS]
    for seasonal in [True,False]:
        for j,species in enumerate(('caribou','ringed seal')):
            print(species,'calendar' if seasonal else 'flat')
            history = [months(r[j]) for r in data]
            print('Early and late estimated totals',sum(sum(v[:36]) for v in history),
                  sum(sum(v[36:]) for v in history))
            rows = [deviations(v,seasonal) for v in history]
            report(rows)
            print('At 6 months, early plus late gap (36ths), local, merge, pool',
                  *[sum(evaluate(rows,6,*policy)[::3]) for policy in [(0,0),(0,1),(1,1)]])
