"""Count dated places in equal windows, retaining calendar uncertainty."""
from collections import Counter, defaultdict
from pathlib import Path
import sys
import numpy as np
import openpyxl
import seaclock as sc

def data(root,offset=None):
    old=sc.Y
    try:
        sc.Y=np.arange(12001)
        curves,_=sc.load(root)
    finally:
        sc.Y=old
    rows=[]
    for r in openpyxl.load_workbook(root/'pots.xlsx',read_only=True,data_only=True)['Database'].values:
        if r[10] not in ('non-ceramic (sambaqui)','non-ceramic','Ceramic'):
            continue
        if r[20].startswith('100%'):
            f,s=int(r[20]=='100% marine'),0
        else:
            f,s=[float(x)/100 for x in r[20].split('%')[0].split(' ± ')]
        p=sc.age(curves,r[17],r[18],f,s,r[21] if offset is None else offset,r[22])
        assert abs(sum(p)-1)<1e-8
        rows.append((r[1].strip(),r[2].strip(),r[10]=='Ceramic',
                     'air' if f==0 else 'sea' if f==1 else 'mixed',
                     (r[5],r[6]),r[9],r[15],p.cumsum()))
    assert len(rows)==426
    return rows

def summary(rows,start,end,key=lambda r:r[0]):
    # BP in (start,end], so the older window excludes the boundary.
    by=defaultdict(list)
    for r in rows:
        by[key(r)].append(r[-1][end]-r[-1][start])
    counts=np.zeros(4)
    for v in by.values():
        counts += [sum(v),max(v),1-np.prod(1-np.array(v)),min(1,sum(v))]
    return counts

def show(rows,cut,width,**kw):
    before=summary(rows,cut,cut+width,**kw)
    after=summary(rows,cut-width,cut,**kw)
    print(cut,width,*('%.3f'%v for v in [*before,*after,before[1]-after[3]]))

def run(root):
    full=data(root)
    rows=[r for r in full if not r[2]]
    n=Counter(r[0] for r in rows)
    print(len(rows),len(n),len(set((r[0],r[4]) for r in rows)),Counter(r[3] for r in rows))
    print('cut width | older dates low independent high | younger same | lower bound on expected drop')
    for w in [200,400,600,800,1000]:
        show(rows,2200,w)
    for t in range(1600,3001,100):
        show(rows,t,600)
    for label,subset in [('SC',[r for r in rows if r[1]=='SC']),
                         ('outside SC',[r for r in rows if r[1]!='SC']),
                         ('single',[r for r in rows if n[r[0]]==1]),
                         ('max 9',[r for r in rows if n[r[0]]<10]),
                         ('with ceramics',full)]+[(k,[r for r in rows if r[3]==k]) for k in ('air','sea','mixed')]:
        print(label,len(subset),len(set(r[0] for r in subset)))
        show(subset,2200,600)
    print('split by coordinates')
    show(rows,2200,600,key=lambda r:(r[0],r[4]))
    print('share coordinates')
    show(rows,2200,600,key=lambda r:r[4])

    top=[site for site,_ in n.most_common(3)]
    print('top by total assays',top)
    for site in top:
        print(site,Counter((r[5],r[6].strip()) for r in rows if r[0]==site))
    print('typology',Counter(r[5] for r in rows))
    print('mound only')
    for t in (2800,2200):
        show([r for r in rows if r[5]=='mound'],t,600)
    other=[r for r in rows if r[0] not in top]
    print('older boundary BP, assays, low independent high, one random per name, top three assays, rest, mixed calibration assays')
    for t in (3400,2800,2200,1600):
        v=summary(rows,t-600,t)
        one=sum((r[-1][t]-r[-1][t-600])/n[r[0]] for r in rows)
        rest=summary(other,t-600,t)[0]
        mixed=summary([r for r in rows if r[3]=='mixed'],t-600,t)[0]
        print(t,*('%.3f'%x for x in [*v,one,v[0]-rest,rest,mixed]))
    print('omit top three')
    for t in [2800,2200]:
        show(other,t,600)
    print('with ceramics')
    show(full,1600,600)
    for dr in [-155,-97]:
        print('shift local offset',dr)
        alt=[r for r in data(root,dr) if not r[2]]
        for t in [2800,2200]:
            show(alt,t,600)

if __name__=='__main__':
    run(Path(sys.argv[1]))
