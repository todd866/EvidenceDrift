"""Bounds on season shares among represented trips under clustered shell sampling."""
from fractions import Fraction as F
from itertools import product
from seasons import counts


def allocations(early,late,transfer):
    for move in product(range(transfer+1),repeat=4):
        if sum(move)==transfer and all(x<=y for x,y in zip(move,late[0])):
            yield ((early[0],tuple(a+b for a,b in zip(early[1],move))),
                   (tuple(a-b for a,b in zip(late[0],move)),late[1]))


def adjacent(rows):
    for i,row in enumerate(rows):
        for j,k in product(range(4),(-1,1)):
            if row[j]:
                copy = list(row)
                copy[j] -= 1
                copy[(j+k)%4] += 1
                yield rows[:i]+(tuple(copy),)+rows[i+1:]


def variants(early,late,transfer,edits):
    for a,b in allocations(early,late,transfer):
        pool = {a+b}
        for _ in range(edits):
            pool |= {new for rows in pool for new in adjacent(rows)}
        for rows in sorted(pool):
            yield rows[:2],rows[2:]


def endpoint(rows,season,cap,high):
    trips = tuple(tuple(x if (j==season)==high else (x+cap-1)//cap
                        for j,x in enumerate(row)) for row in rows)
    return F(sum(row[season] for row in trips),sum(map(sum,trips))),trips


def bounds(cases,season,cap):
    values = []
    for a,b in cases:
        if season==3:
            a,b=b,a
        for high in (False,True):
            x,t = endpoint(a,season,cap,high)
            y,u = endpoint(b,season,cap,not high)
            values.append((x-y,(x,y),a,b,t,u))
    return min(values),max(values)


def totals(rows,cap):
    # Independent within-cell partitions yield consecutive trip totals per season.
    return list(product(*(range(sum((n+cap-1)//cap for n in col),sum(col)+1)
                          for col in zip(*rows))))


def reverse(early,late,transfer,cap):
    for a,b in allocations(early,late,transfer):
        for x,y in product(totals(a,cap),totals(b,cap)):
            if x[2]*sum(y)<y[2]*sum(x) and x[3]*sum(y)>y[3]*sum(x):
                yield a,b,x,y


if __name__ == '__main__':
    levels,rows = counts()
    early,late = tuple(r[2:6] for r in rows[6:4:-1]),tuple(r[2:6] for r in rows[4:2:-1])
    print('LBSR ALBS SADBS OBS1',early,late)
    assert levels[2:4]==[15,7] and list(map(sum,(late[0],early[1])))==[17,5]
    print('transfer edits cap | autumn early excess and winter late excess (percentage points)')
    for transfer,edits in product((0,2),(0,1,2)):
        cases = list(variants(early,late,transfer,edits))
        for cap in (1,2,3,4,5,7,99):
            spans = [bounds(cases,j,cap) for j in (2,3)]
            print(transfer,edits,cap,*(f'{float(100*v[0]):+.3f}' for pair in spans for v in pair))
            if cap in (3,99) and edits<=1:
                for low,_ in spans:
                    print('  lower witness',*low)
    print('strict reversal of both directions on the same trips')
    for transfer in (0,2):
        for cap in (1,2,3,4,5,7,99):
            print(transfer,cap,next(reverse(early,late,transfer,cap),None))
    print('Klasies spring trip share intervals, oldest to youngest')
    for cap in (1,2,3,4,5,7,8):
        spans = [[endpoint((r[2:6],),0,cap,high)[0] for high in (False,True)]
                 for r in rows[:7:-1]]
        print(cap,*('..'.join(map(str,pair)) for pair in spans))
