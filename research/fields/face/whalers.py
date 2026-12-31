"""Aggregate comparisons only. 'Hit' means an explicit annotation."""
from collections import Counter
from itertools import combinations
from math import comb
from statistics import mean
import sys
import re
import openpyxl


def load(path):
    book = openpyxl.load_workbook(path,read_only=True,data_only=True)
    sheet = book.worksheets[0]
    rows = []
    for a in list(sheet.values)[1:]:
        if a[0] not in ('I','II','III') or not a[10]:
            continue
        description = a[10].lower()
        hit = 'costoclavic' in description
        assert hit == ('kayaker' in description) == ('costoclavic' in a[13].lower())
        grade, = re.findall('S[1-4]',a[5])
        rows.append(dict(year=a[1],phase=a[0],zone=a[4],grade=grade,
                         hit=hit,mentioned='clavic' in description,dated=bool(a[15]),
                         height=float(a[8].split()[0]),length=len(a[10])))
    book.close()
    return sorted(rows,key=lambda a:a['year'])


def scan(rows, stratify=False):
    n = len(rows)
    cuts = [i for i in range(1,n) if rows[i-1]['year']!=rows[i]['year']]
    observed = tuple(i for i,row in enumerate(rows) if row['hit'])
    m = len(observed)
    def score(ids):
        # Absolute deviation of cumulative hits from expectation, times n.
        return max(abs(n*sum(j<i for j in ids)-m*i) for i in cuts)
    def strata(ids):
        return Counter(rows[j]['grade'] for j in ids)
    target = score(observed)
    counts = strata(observed)
    total = tail = 0
    for ids in combinations(range(n),m):
        if stratify and strata(ids)!=counts:
            continue
        total += 1
        tail += score(ids)>=target
    return target,tail,total


def main(rows):
    assert len(rows)==19 and sum(a['hit'] for a in rows)==5
    def report(group):
        return [len(group)]+[sum(a[k] for a in group) for k in ('hit','mentioned','dated')]
    print('Year, examined, explicit marker, clavicle mentioned, date field filled')
    for year in sorted(set(a['year'] for a in rows)):
        print(year,*report([a for a in rows if a['year']==year]))
    print('Stature cm overall, explicit, remainder',
          *(round(mean(a['height'] for a in g),2) for g in
            [rows]+[[a for a in rows if a['hit']==h] for h in (True,False)]))
    print('Five at or before 1986, fixed split',comb(8,5),comb(19,5))
    print('Scan: score, tail, assignments. Repeat fixing surface grade totals.')
    for label,group in [('All',rows),('Phase I',[a for a in rows if a['phase']=='I']),
                        ('Clavicle text',[a for a in rows if a['mentioned']]),
                        ('Phase I clavicle text',[a for a in rows if a['mentioned'] and a['phase']=='I'])]:
        print(label,scan(group),scan(group,True))
    # Sensitivity to incomplete narrative reports.
    for year in sorted({a['year'] for a in rows if a['year']>1986}):
        new = [a.copy() for a in rows]
        next(a for a in new if a['year']==year)['hit'] = True
        print('One extra annotation in',year,scan(new))


if __name__=='__main__':
    main(load(sys.argv[1]))
