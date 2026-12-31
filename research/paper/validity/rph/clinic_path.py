"""Aggregate checks only. Never output reconstructed clinic counts."""
import csv
import hashlib
import math
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

from clinic_order import parse, AGES
from new_patient import discordant, read_four

DIGEST = {
    2020: '8144fbbdf2993a7bdc97db36810d876fcb17dca1d5c44d014d5c5e6ca5588bd7',
    2021: '9536653c56592d73a24b93155e7c10adf65d96b07ed9c440d5262e7430248fc3',
    2023: 'f2e2ae4e59f68e8f7a87972eb5ea1aec5ae46944fb4c148c16e863348bbc048f',
}


def read_path(root, year, digests=DIGEST):
    file = root/f'path{year}.csv'
    if hashlib.sha256(file.read_bytes()).hexdigest() != digests[year]:
        raise ValueError('snapshot changed')
    out = defaultdict(lambda: defaultdict(dict))
    with file.open() as stream:
        for row in csv.DictReader(stream):
            if row['clinicid'] == '9999':
                continue
            rec = out[row['breakout'].replace('–','-')][row['locationabbr'],row['clinicid']]
            q, s = row['questionid'], row['data_value']
            if q in rec or int(row['year']) != year:
                raise ValueError('duplicate or wrong year')
            rec[q] = (int(s) if s.isdecimal() else None) if q in ('Q301','Q305','Q308') else parse(s)
    if set(out) != set(AGES):
        raise ValueError('age coverage')
    return out


def feasible(counts, rates):
    # p in tenths of a percent, inclusive rounding ties.
    low = max([0]+[((2*p-1)*n+1999)//2000 for n,p in zip(counts,rates,strict=True)])
    high = min([*counts]+[((2*p+1)*n)//2000 for n,p in zip(counts,rates,strict=True)])
    return max(0, high-low+1)


def audit(rows, ranks):
    valid = {}
    complete = mismatched = incompatible = ambiguous = 0
    for k, row in rows.items():
        counts = tuple(row.get(q) for q in ('Q301','Q305','Q308'))
        rates = tuple(row.get(q) for q in ('Q303','Q306','Q309'))
        if not all(counts) or None in rates:
            continue
        complete += 1
        if counts[1] > counts[0]:
            raise ValueError('more actual than intended')
        n = feasible(counts, rates)
        incompatible += n == 0
        ambiguous += n > 1
        if k not in ranks or (rates[0],rates[2]) != (ranks[k]['Q011'],ranks[k]['Q019']):
            mismatched += 1
        elif n:
            valid[k] = counts
    return valid, [len(rows),complete,mismatched,incompatible,ambiguous,len(valid)]


def contrast(r, t):
    i,a,x = r
    j,b,y = t
    return (math.log((a*j)/(b*i)), math.log((x*b)/(y*a)),
            b > min(b,y)*a, a > min(a,x)*b,
            min(b,y)*a > b and min(a,x)*b > a)


def main(root):
    w = csv.writer(sys.stdout, lineterminator='\n')
    w.writerow('year age gap_tenths cells complete mismatch incompatible ambiguous usable pairs included clinics states completion_log intensity_log completion_positive intensity_positive forced_R forced_T both_possible'.split())
    for year in DIGEST:
        rows, ranks = read_path(root,year), read_four(root,year)
        for age in AGES:
            valid, audit_row = audit(rows[age],ranks[age])
            for gap in (1,50):
                edges = [(r,t) for r,t in discordant(ranks[age],gap,False) if r[0]==t[0]]
                kept = [(r,t) for r,t in edges if r in valid and t in valid]
                clinics = {k for pair in kept for k in pair}
                cells = [contrast(valid[r],valid[t]) for r,t in kept]
                columns = list(zip(*cells))
                stats = ([round(mean(c),6) for c in columns[:2]] +
                         [sum(x>0 for x in c) for c in columns]) if cells else ['']*7
                w.writerow([year,age,gap,*audit_row,len(edges),len(kept),len(clinics),
                            len({k[0] for k in clinics}),*stats])


if __name__ == '__main__':
    main(Path(sys.argv[1]))
