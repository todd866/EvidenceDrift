"""Anonymous pair comparisons within CDC reporting year, age and diagnosis."""
import csv,hashlib,itertools,re,sys
from collections import defaultdict
from pathlib import Path

AGES=('<35','35-37','38-40','>40')
DIGEST={2023:'fed84c15753617e9d948153d4e122c1a9f10187c73791b0f463cbb19d834347c',
        2022:'9019182fc780a26e50f639fef34bba9dd77eb479e2c0daf147e576822cc2bec6'}


def parse(s):
    return int(s.replace('.','')) if re.fullmatch(r'[0-9]+\.[0-9]',s) else None


def load(root,y):
    f=root/f'cdc{y}.csv'
    if hashlib.sha256(f.read_bytes()).hexdigest()!=DIGEST[y]:
        raise ValueError('snapshot mismatch')
    groups=defaultdict(lambda:defaultdict(dict))
    with f.open() as stream:
        for r in csv.DictReader(stream):
            if r['clinicid']=='9999':
                continue
            k=r['filterid'],r['breakout'].replace('–','-')
            row=groups[k][r['locationabbr'],r['clinicid']]
            q=r['questionid']
            if q in row:
                raise ValueError('repeated cell')
            row[q]=parse(r['data_value'])
    if len(groups)!=36 or any(set(r)!={'Q011','Q019','Q023'} for g in groups.values() for r in g.values()):
        raise ValueError('incomplete cells')
    return groups


def pairs(group,zero=False):
    return {k:(r['Q011'],r['Q019'],r['Q023']) for k,r in group.items()
            if all(r[q] is not None and (zero or r[q]>0) for q in ('Q011','Q019'))}


def top(rows,i):
    nums=sorted(v[i] for v in rows.values())
    if not nums:
        return set()
    j,r=divmod(3*(len(nums)-1),4)
    limit=nums[j]*(4-r)+nums[min(j+1,len(nums)-1)]*r
    return {k for k,v in rows.items() if 4*v[i]>limit}


def fits(x,y,z):
    # x,y are percentages in tenths, z is transfers per intention in tenths.
    return (max(0,2*y-1)*max(0,2*z-1)<=20*(2*x+1)
            and (2*y+1)*(2*z+1)>=20*(2*x-1))


def order(a,b,gap):
    x,y=a[0]-b[0],a[1]-b[1]
    if min(abs(x),abs(y))<gap:
        return 0
    return (1 if x>0 else -1) if x*y<0 else 2


def stats(rows,prior,gap):
    eligible=reverse=both=oldflip=persist=0
    for i,j in itertools.combinations(rows,2):
        d=order(rows[i],rows[j],gap)
        if not d:
            continue
        eligible+=1
        reverse+=d!=2
        if i in prior and j in prior:
            old=order(prior[i],prior[j],gap)
            if old:
                both+=1
                oldflip+=old!=2
                persist+=old!=2 and d==old
    x,y=top(rows,0),top(rows,1)
    check=[fits(*r) for r in rows.values() if r[2] is not None]
    return [len(rows),eligible,reverse,len(x),len(y),len(x&y),len(check),check.count(False),both,oldflip,persist]


def report(root,out):
    data={y:load(root,y) for y in DIGEST}
    w=csv.writer(out,lineterminator='\n')
    w.writerow('year filter age gap zero total paired ordered reversed top_intended top_transfer shared checked incompatible both_years reversed_prior persistent'.split())
    for y,g in data.items():
        for k in sorted(g):
            for zero in (False,True):
                for gap in (1,50):
                    prior=pairs(data[2022][k],zero) if y==2023 else {}
                    w.writerow([y,*k,gap,int(zero),len(g[k]),*stats(pairs(g[k],zero),prior,gap)])


if __name__=='__main__':
    report(Path(sys.argv[1]),sys.stdout)
