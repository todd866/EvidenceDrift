"""Annual and common-hospital reconstructions. No imputation of blank cells."""
import csv
import hashlib
import sys
from fractions import Fraction as F
from pathlib import Path

PDF = {
    'swe26': '9690044e0a9401afffd3219dc95f98bdac57e678a8adacf1823db1fc06a5bda7',
    2022: '33f97eb758d0baa1c47b226ea1288b29a5dbf81e468c2c35335cbc4b19dd7a41',
    2023: 'e970a7b3afd56e46a630e58c6f672d1a295956370be1646d678559b36ea1a3f4',
    2024: '906c92fdf1cdda06a6f489149009bbcfa5bbae37006dc5c191565099344b0a8b',
}


def recover(n, pct):
    tick = 10 * F(pct)
    if n <= 0 or tick.denominator != 1 or not 0 <= tick <= 1000:
        raise ValueError((n, pct))
    options = [k for k in range(n+1) if abs(2000*k-2*n*int(tick)) <= n]
    if len(options) != 1:
        raise ValueError(options)
    return options[0]


def load():
    with Path(__file__).with_name('ntr.csv').open() as f:
        rows = list(csv.DictReader(f))
    records = {r['hospital']: r for r in rows}
    if len(records) != len(rows) or len(rows) != 39:
        raise ValueError('hospital key')
    return records


def panels(records):
    old, mid, new = {}, {}, {}
    for k, r in records.items():
        if r['search22'] == 'remaining':
            old[k] = int(r['miss22']), int(r['severe22'])
        if r['severe23']:
            mid[k] = int(r['miss23']), int(r['severe23'])
        if r['severe24']:
            n = int(r['severe24'])
            new[k] = recover(n,r['miss_pct24']), n
    return old,mid,new


def total(panel, keys=None):
    keys = list(panel if keys is None else keys)
    return tuple(sum(panel[k][j] for k in keys) for j in (0,1))


def rate(panel, keys=None):
    return F(*total(panel,keys))


def standard(panel, weights, keys):
    return sum(F(*panel[k])*weights[k][1] for k in keys) / total(weights,keys)[1]


def audit():
    records = load()
    old, mid, new = panels(records)
    same = mid.keys() & new.keys()
    common = same & old.keys()
    for role in ('none','unfinished','ceased','remaining'):
        group = [r for r in records.values() if r['search22']==role]
        print(role,len(group),*(sum(int(r[j]) for r in group) for j in ('miss22','severe22')))
    for cohort in (old,mid,new):
        print('annual',len(cohort),total(cohort),'three-year',len(common),total(cohort,common))
    for cohort in (mid,new):
        print('shared',len(same),total(cohort,same),'others',total(cohort,cohort.keys()-same))
        print('fixed-weight change (pp)',float(100*(standard(new,cohort,same)-standard(mid,cohort,same))))
    print('sign changes',sorted(k for k in same if rate(mid,same-{k}) <= rate(new,same-{k})))
    print('2023 residuals',[(k,n-m-int(records[k]['team23'])) for k,(m,n) in mid.items()
                            if n-m!=int(records[k]['team23'])])
    all_n = severe = teams = low = 0
    residual = {}
    for k,r in records.items():
        if not r['all24']:
            continue
        n,t = int(r['all24']),int(r['team24'])
        s,l = recover(n,r['severe_pct24']), recover(t,r['low_pct24'])
        all_n += n
        severe += s
        teams += t
        low += l
        if k in new:
            if new[k][1] != s:
                raise ValueError(k)
            if (x:=s-new[k][0]-(t-l)):
                residual[k]=x
    print('2024',all_n,severe,teams,low,'conditional residuals',residual)
    print('change share',float(1-(rate(new,same)-rate(mid,same))/(rate(new)-rate(mid))))


if __name__=='__main__':
    for year,sha in PDF.items():
        if hashlib.sha256((Path(sys.argv[1])/'ntr'/f'{year}.pdf').read_bytes()).hexdigest()!=sha:
            raise ValueError(year)
    audit()
