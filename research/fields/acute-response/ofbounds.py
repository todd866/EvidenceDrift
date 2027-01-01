"""Synthetic feasibility certificate. Rows are counts, never individual records."""
# For each GAD-7 value 0..21, a constructed programme count, control count,
# and count with any anxiety follow-up across both arms. No observed histograms.
rows = [
    (57, 10, 42),
    (71, 42, 80),
    (70, 39, 78),
    (42, 30, 42),
    (29, 6, 16),
    (34, 20, 42),
    (36, 12, 45),
    (7, 12, 7),
    (34, 7, 38),
    (7, 6, 9),
    (17, 14, 24),
    (20, 8, 26),
    (9, 8, 11),
    (4, 3, 5),
    (4, 12, 14),
    (10, 3, 5),
    (3, 13, 14),
    (3, 5, 5),
    (3, 3, 4),
    (11, 7, 9),
    (16, 13, 23),
    (3, 10, 11),
]


def check(hist, n, mean, sd):
    # Strict nearest-hundredth inequalities for mean and sample SD.
    s = sum(i*v for i,v in enumerate(hist))
    q = sum(i*i*v for i,v in enumerate(hist))
    assert sum(hist) == n and min(hist) >= 0
    assert (2*mean-1)*n < 200*s < (2*mean+1)*n
    variance = 40000*(n*q-s*s)
    assert (2*sd-1)**2*n*(n-1) < variance < (2*sd+1)**2*n*(n-1)


p,c,f = zip(*rows)
u = [a+b-r for a,b,r in rows]
assert len(rows) == 22
check(p,490,556,548)
check(c,283,751,652)
check(f,550,650,595)
check(u,223,571,595)
assert [sum(h[10:]) for h in (p,c,f,u)] == [103,99,151,51]
assert sum(p)+sum(c) == 773 and sum(f[10:])+sum(u[10:]) == 202


def options(part):
    # One feasible vector of programme return counts for every attainable sum.
    out = {0: ()}
    for a,b,r in part:
        out = {k+x: v+(x,) for k,v in out.items()
               for x in range(max(0,r-b), min(a,r)+1)}
    return out


low, high = options(rows[:10]), options(rows[10:])
assert set(low) == set(range(220,360)) and set(high) == set(range(52,97))
allowed = sorted(x for x in high if 351-x in low)
assert allowed == list(range(52,97))
for x in allowed:
    arm = low[351-x] + high[x]
    cells = [(v,a-v,r-v,b-r+v) for (a,b,r),v in zip(rows,arm)]
    assert min(map(min,cells)) >= 0
    assert list(map(sum,zip(*cells))) == [351,139,199,84]
    # Allocate 11 missing baseline scores identically across the four cells.
    assert [sum(col)+m for col,m in zip(zip(*cells),(4,3,2,2))] == [355,142,201,86]
    if x in (52,96):
        print('elevated follow-up: programme, control, difference in pp',
              x,151-x,round(100*(x/103-(151-x)/99),2))
print('attainable high counts',min(allowed),max(allowed),len(allowed))
