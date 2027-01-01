"""Qafzeh layer comparison. Sources and limits in TERRACE.md."""
from fractions import Fraction as F
from collections import Counter

# Table 2 volume in 0.01 cubic metres, ochre, human remains column,
# Table 3 weighed count and summed centigrams (Hovers et al. 2003).
rows = {
    24: (67, 4, 0, 4, 16196),
    23: (120, 3, 0, 3, 2091),
    22: (108, 6, 1, 6, 6622),
    21: (225, 21, 0, 18, 38293),
    19: (310, 20, 1, 13, 22051),
    18: (80, 2, 0, 2, 4348),
    17: (335, 15, 13, 10, 24139),
}
# Bar-Yosef Mayer et al. 2009, shell descriptions in catalogue order by layer
places = {24: 'C12 B14 B14', 23: 'C11', 22: 'C12', 21: 'C10 C11 C11 C13 B15'}

def group(keys):
    return tuple(map(sum, zip(*(rows[k] for k in keys))))

def bounds(missing, early=34, late=37):
    return (F(early*725, (late+missing)*520), F((early+missing)*725, late*520))

def all_early(events, relative_late=F(1)):
    return (F(520)/(520+725*relative_late))**events

def report():
    print('layer shells pieces/m3 weighed_g/m3')
    for k,(v,n,h,w,g) in rows.items():
        print(k, len(places.get(k,'').split()), f'{100*n/v:.3f} {g/v:.3f}')
    e,l = group(places), group(rows.keys()-places.keys())
    print('early and later totals in input units',e,l)
    print('shell squares',sorted(Counter(' '.join(places.values()).split()).items()))
    for keys in [list(places), [22,23,24]]:
        a = group(keys)
        print('early/later ratios, pieces and measured weight', keys,
              *(f'{a[i]*l[0]/(l[i]*a[0]):.4f}' for i in [1,4]))
    print('extra late grams to tie, no extra early grams',float(F(e[4]*l[0],e[0]*100)-F(l[4],100)))
    print('13 extra pieces, relative density extremes',*(round(float(x),4) for x in bounds(13)))
    print('independent deposits, chance all early (equal recovery, half later recovery)')
    for k in (1,2,3,4,5,10):
        print(k, *(f'{float(all_early(k,r)):.6f}' for r in (1,F(1,2))))

if __name__ == '__main__':
    report()

# Hovers Table 1, centigrams by excavation square. '?' lacks a square.
# Assign the boundary entry C13-93 to XXII for display only.
catalogue = {
    24: dict(C12=[3177,6958], C11=[1119], C10=[4943]),
    23: dict(C10=[1481,519], C11=[78]),
    22: dict(C13=[1609], A12=[1015], B12=[660,993], C12=[2345], A13=[520]),
    21: {'B12':[6771], 'C11':[1075,18,927,389,807,218,455,3740],
         '?':[4255], 'C13':[3961,570], 'B14':[5641,5778],
         'C12':[2382], 'C10':[208,721,378]},
}

def join():
    total = 0
    for k,d in catalogue.items():
        weights = [g for group_weights in d.values() for g in group_weights]
        total += sum(weights)
        shared = [s for s in places[k].split() if s in d]
        print(k, shared, 'entries, grams, excess over Table 3 in cg',
              len(weights),sum(weights)/100,sum(weights)-rows[k][4])
    print('catalogue early g',total/100,'ratio vs later Table 3',round(total*725/(520*50538),4))

if __name__ == '__main__':
    join()
