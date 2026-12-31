"""Test the strict per-transfer advantage asserted in two guides."""
import csv
import sys
from pathlib import Path
from clinic_path import AGES, DIGEST, audit, parse, read_four, read_path

SNAPSHOTS = {**DIGEST, 2022:'bf8b296a8b70fb24d397e8146eacec691ba10fb01a269b0db2f15abc5a214d4c'}


def national(root, year):
    # Caller has checked both file digests via read_four and read_path.
    result = {}
    with (root/f'path{year}.csv').open() as f:
        for row in csv.DictReader(f):
            if row['clinicid'] != '9999':
                continue
            age = row['breakout'].replace('–','-')
            q = row['questionid']
            if (age,q) in result and result[age,q] != row['data_value']:
                raise ValueError('conflicting national row')
            result[age,q] = row['data_value']
    return {a: [int(result[a,'Q301']),int(result[a,'Q308']),
                parse(result[a,'Q303']),parse(result[a,'Q309'])] for a in AGES}


def summarize(rows):
    low = {key for key,d in rows if d<0}
    return [len(rows), sum(d<0 for _,d in rows), sum(d==0 for _,d in rows),
            sum(d>0 for _,d in rows), sum(d<=-50 for _,d in rows),
            len({k for k,_ in rows}), len(low)]


def run(root, stream):
    w = csv.writer(stream,lineterminator='\n')
    w.writerow('year age scope eligible lower equal higher lower_by_5pp clinics clinics_lower national_I national_X national_I_tenths national_X_tenths'.split())
    examples = []
    for y in sorted(SNAPSHOTS):
        ranks = read_four(root,y)
        path = read_path(root,y,SNAPSHOTS)
        rates = national(root,y)
        for scope in ('published','verified'):
            total = []
            for age in AGES:
                kept = []
                valid, _ = audit(path[age],ranks[age])
                for k,rec in ranks[age].items():
                    i,t = rec['Q011'],rec['Q019']
                    if not i or not t:
                        continue
                    if scope=='verified':
                        if k not in valid:
                            continue
                        a,_,b = valid[k]
                        if (t-i)*(a-b)<0 or (a==b and i!=t):
                            raise ValueError('check rounding and denominator order')
                        if y==2023 and age=='<35' and i-t>=50 and min(a,b)>=100:
                            examples.append((i-t,a,b,i,t))
                    kept.append((k,t-i))
                total.extend(kept)
                w.writerow([y,age,scope,*summarize(kept),*rates[age]])
            w.writerow([y,'all',scope,*summarize(total),*['']*4])
    if national(root,2022)['<35'] != [62780,63474,497,491]:
        raise ValueError('national witness no longer matches RateAdvice.lean')
    return min(examples)


if __name__=='__main__':
    if sys.argv[2:] == ['--fetch-2022']:
        from clinic_path_fetch import fetch
        fetch(Path(sys.argv[1]),2022,'xxba-k32n')
    else:
        print('example gap,I,X,I_rate,X_rate in tenths',run(Path(sys.argv[1]),sys.stdout),file=sys.stderr)
