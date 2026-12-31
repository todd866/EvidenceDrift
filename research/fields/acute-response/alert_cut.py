"""Wilimitis Table 3. Inputs in tenths of one percent, inclusive rounding."""
N, POS = 120398, 205
NEG = N - POS
# threshold, model, sensitivity range, specificity range, PPV range
rows = [
    (90, "screen", 766,766,760,760,5,5),
    (90, "combined", 776,795,901,901,13,14),
    (95, "screen", 732,732,951,951,25,25),
    (95, "combined", 702,756,950,951,23,26),
    (99, "screen", 244,244,990,990,41,41),
    (99, "combined", 210,244,990,990,36,41),
    (99, "records", 117,117,990,990,20,20),
]


def bounds(n, lo, hi):
    return ((2*lo-1)*n+1999)//2000, (2*hi+1)*n//2000


for cut, model, sl, sh, cl, ch, pl, ph in rows:
    low, high = bounds(POS, sl, sh)
    tn_min, tn_max = bounds(NEG, cl, ch)
    feasible = []
    for k in range(low, high+1):
        least = max(k+NEG-tn_max, (2000*k+2*ph)//(2*ph+1))
        most = min(k+NEG-tn_min, 2000*k//(2*pl-1))
        if least <= most:
            feasible.append((k, least, most))
    assert (feasible[0][0], feasible[-1][0]) == (low, high)
    print(cut, model, "events", low, high, "flags",
          min(x[1] for x in feasible), max(x[2] for x in feasible))
for x, y in [(121,12), (63,11)]:
    print(round(100*(x/289-y/307), 2))
