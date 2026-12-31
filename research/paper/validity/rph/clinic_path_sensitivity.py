"""Cross-table check and stronger, explicit constraints on the hidden allocation."""
import csv
import hashlib
import sys
from pathlib import Path

from clinic_path import AGES, audit, discordant, feasible, parse, read_four, read_path


def verify(root, rows):
    path = root/'verify2023.csv'
    if hashlib.sha256(path.read_bytes()).hexdigest() != 'c0fded6def9fcb030d6a7b5d882bac9c6738857b0589e6d5352077880640fbbb':
        raise ValueError('snapshot changed')
    index = {}
    with path.open() as stream:
        for r in csv.DictReader(stream):
            key = r['breakout'].replace('–','-'), (r['locationabbr'],r['clinicid']), r['questionid']
            if key in index or r['filterid'] != 'F009':
                raise ValueError('duplicate or wrong scope')
            index[key] = parse(r['data_value'])
    checked = 0
    for age in AGES:
        for key, rec in rows[age].items():
            rates = tuple(rec.get(q) for q in ('Q303','Q306','Q309'))
            if None in rates:
                continue
            other = tuple(index.get((age,key,q)) for q in ('Q011','Q015','Q019'))
            if rates != other:
                raise ValueError('table disagreement')
            checked += 1
            counts = tuple(rec.get(q) for q in ('Q301','Q305','Q308'))
            if all(counts) and not feasible(counts,rates):
                print('incompatible',age,counts,rates,file=sys.stderr)
    print('matching triples',checked,file=sys.stderr)


def bounds(a, x, births, cap):
    low = max(1, births, (x+cap-1)//cap if cap else 1)
    high = min(a,x)
    return (low,high) if low <= high else None


def classify(r,t,cap):
    a,x,d = r
    b,y,e = t
    m,n = bounds(a,x,d,cap),bounds(b,y,e,cap)
    if not m or not n:
        return 'excluded'
    lo, hi = m[0]*b-n[1]*a, m[1]*b-n[0]*a
    if lo > 0:
        return 'R'
    if hi < 0:
        return 'T'
    return 'both' if lo < 0 < hi else 'tie_boundary'


def main(root):
    rows = read_path(root,2023)
    verify(root,rows)
    ranks = read_four(root,2023)
    w = csv.writer(sys.stdout,lineterminator='\n')
    labels = ['excluded','R','T','both','tie_boundary']
    w.writerow(['age','cap','pairs',*labels])
    for age in AGES:
        valid, _ = audit(rows[age],ranks[age])
        values = {}
        for key,(i,a,x) in valid.items():
            p = rows[age][key]['Q303']
            values[key] = a,x,max(0,((2*p-1)*i+1999)//2000,
                ((2*rows[age][key]['Q306']-1)*a+1999)//2000,
                ((2*rows[age][key]['Q309']-1)*x+1999)//2000)
        pairs = [(values[r],values[t]) for r,t in discordant(ranks[age],50,False)
                 if r[0]==t[0] and r in values and t in values]
        for cap in (0,4,3,2,1):
            results = [classify(r,t,cap) for r,t in pairs]
            w.writerow([age,cap,len(results),*(results.count(s) for s in labels)])


if __name__ == '__main__':
    main(Path(sys.argv[1]))
