"""Invert displayed percentages and enumerate every compatible three-way table."""
from fractions import Fraction as F
import csv
import hashlib
from itertools import product
from pathlib import Path
import sys
import urllib.request
from xml.etree import ElementTree as E
from arm_screen import text
from selection_bounds import compatible

HASHES={
    'PMC9727708':'3488071b069bde85c8715486bf49dc06d8389ac9216aae758574f2efbf6bde04',
    'PMC7784821':'50fa69e21ac403a164b3370e4d9b66a862bb4121d5c7181cd8fbfd27a2b75f02',
    'PMC7539950':'08dbac6cc3b96f86ec1a5e76f7c4db57618f5d66f6e9f70655a0a6ab4f75bac8'}


def tables(folder,p):
    path=folder/(p+'.xml')
    raw=path.read_bytes() if path.exists() else urllib.request.urlopen(
        f'https://pmc-oa-opendata.s3.amazonaws.com/{p}.1/{p}.1.xml',timeout=40).read()
    if hashlib.sha256(raw).hexdigest()!=HASHES[p]:
        raise ValueError(p)
    return [[[text(c) for c in r] for r in t.iter('tr')]
            for t in E.fromstring(raw).iter('table-wrap')]


def counts(n,row):
    result=[]
    for s in row:
        if s.endswith('%'):
            k=F(s[:-1])*10
            if k.denominator!=1:
                raise ValueError('unexpected precision')
            x,=compatible(n,int(k))
            result.append(x)
    return result


def margins(folder):
    _,a,b,c,_=tables(folder,'PMC9727708')
    history=counts(749,a[2])
    levels=counts(749,b[2])
    by_level=[] # initialise in low, likely, certain order
    for size,s in zip(levels,b[-1][1:4],strict=True):
        x,=counts(size,[s])
        by_level.append(x)
    grouped=list(zip(levels,by_level,strict=True))
    for (n,h),r in zip(grouped,a[-3:][::-1],strict=True):
        for k,s,cell in zip(history,r[1:3],[n-h,h],strict=True):
            # Table 3 fixes 17 independently. Double rounding yields 14.05 then 14.1.
            if (k,s,cell)==(121,'14.1%',17):
                continue
            if counts(k,[s])!=[cell]:
                raise ValueError('opposite conditional disagrees')
    by_history=[counts(n,r) for n,r in zip(history,[c[9],c[8]],strict=True)]
    by_cert=[counts(n,r) for n,r in zip(levels,c[11:14][::-1],strict=True)]
    for sizes,rows in [(history,by_history),(levels,by_cert)]:
        if list(map(sum,rows))!=sizes or list(map(sum,zip(*rows)))!=counts(749,c[3]):
            raise ValueError('margins disagree')
    if sum(by_level)!=history[1] or sum(history)!=749 or sum(levels)!=749:
        raise ValueError('sample mismatch')
    return [(n,h,r[0]) for (n,h),r in zip(grouped,by_cert)],by_history[1][0]


def completions(strata,target):
    # (size, history positive, nonuser). Free cell = history positive nonuser.
    if any(not (0<h<n and 0<=u<=n) for n,h,u in strata):
        raise ValueError('invalid stratum')
    choices=[range(max(0,h+u-n),min(h,u)+1) for n,h,u in strata]
    for cells in product(*choices):
        if sum(cells)==target:
            differences=[F(x,h)-F(u-x,n-h) for x,(n,h,u) in zip(cells,strata)]
            yield (*cells,*differences)


def checks(folder):
    us=tables(folder,'PMC7784821')[0]
    data=[[int(s.replace(',','')) for s in r[1:]] for r in us if r[0]=='n']
    if len(data)!=3 or any(a+b!=t for a,b,t in data[:2]):
        raise ValueError('row totals')
    computed=list(map(sum,zip(*data[:2])))
    gh=tables(folder,'PMC7539950')[1]
    reason,=[r for r in gh if 'tried unsuccessfully' in r[0]]
    return computed,data[2],reason[1:7]


if __name__=='__main__':
    folder=Path(sys.argv[1])
    print(checks(folder),file=sys.stderr)
    args=margins(folder)
    print(args,file=sys.stderr)
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('unlikely likely certain diff_unlikely diff_likely diff_certain'.split())
    out.writerows(completions(*args))
