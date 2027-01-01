"""Aggregate reanalysis of S4 and S5 in Wilkins et al. (2017)."""
from collections import Counter,defaultdict,namedtuple
from pathlib import Path
from statistics import mean,median
from math import floor
from sys import argv
import openpyxl

S=('MIS5','MIS4','MIS3')
Piece=namedtuple('Piece','stage batch kind cortex lustre mass ratio z x y pre')
def read(path):
    from zipfile import ZipFile
    import re
    with ZipFile(path/'methods') as z:
        form=' '.join(re.sub('<[^>]*>',' ',z.read('word/document.xml').decode()).split())
    assert 'Condition2=VisibleLuster Yes' in form.split('[PreHeatArea]')[1].split('[PlatformPreHeatSurface]')[0]
    book=openpyxl.load_workbook(path/'s4.xlsx',read_only=True,data_only=True)
    ref={(m,t):n for k,m,v,t,n,*_ in book['Table D'].values if k=='Silcrete' and v=='VisibleLuster'}
    book.close()
    book=openpyxl.load_workbook(path/'s5.xlsx',read_only=True,data_only=True)
    rows=book['Raw Data'].values
    h=next(rows)
    ix=[h.index(k) for k in ('MIS','Researcher','LithicArtifactClass','CortexArea','VisibleLuster',
        'Mass','Edge Length to Mass EL/M','Elevation','Easting','Northing','PreHeatArea')]
    d=[Piece(*(r[i] for i in ix)) for r in rows if r[h.index('RawMaterialSimple')]=='Silcrete' and r[ix[0]] in S]
    book.close()
    assert {p.cortex for p in d}=={None,0,1,'Partial'}
    for t in S:
        a=Counter(p.lustre for p in d if p.stage==t)
        for l in ['NoLustre','YesLustre']:
            assert a[l]==ref[t,l]
        assert a['NoLustre']+a['YesLustre']==ref[t,'Total']
    return d

def dull(p):
    return p.lustre=='NoLustre'

def rate(a):
    return mean(map(dull,a))

def groups(a,key):
    bins=defaultdict(list)
    for p in a:
        bins[key(p)].append(p)
    return bins

def standard(A,B,key):
    a,b=groups(A,key),groups(B,key)
    shared=a.keys()&b.keys()
    if not shared:
        return (0,0,0)
    weights={k:min(len(a[k]),len(b[k])) for k in shared}
    return (len(shared),sum(weights.values()),round(100*sum(
        weights[k]*(rate(a[k])-rate(b[k])) for k in shared)/sum(weights.values()),3))

def run(d):
    main=Counter(p.batch for p in d if p.stage=='MIS4').most_common()[0][0]
    codes={p.batch for p in d}
    assert len(codes)==6 and None not in codes
    data={t:[p for p in d if p.stage==t and p.lustre] for t in S}
    for t,a in data.items():
        print(t,'all silcrete',sum(p.stage==t for p in d))
        for label,g in [('pooled',a),('largest',[p for p in a if p.batch==main]),('others',[p for p in a if p.batch!=main])]:
            b=[p for p in g if dull(p)]
            c=[p for p in g if p.kind in ['FlakeFlakeFrag','BladeBladeFrag']]
            print(label,'dull/N',len(b),len(g),'%.2f'%(100*rate(g)),
                  'dull+cortex, unknown cortex in dull, recorded cortex N',
                  sum(p.cortex in [1,'Partial'] for p in b),sum(p.cortex is None for p in b),
                  sum(p.cortex is not None for p in g),'dull/flake-blade N',sum(map(dull,c)),len(c))
        for label,flag in [('largest',True),('others',False)]:
            z=[p for p in d if p.stage==t and (p.batch==main)==flag]
            u=Counter(p.pre for p in z if p.lustre=='YesLustre')
            print('preheat',label,'positive zero blank, entries without affirmative lustre',
                  u[1]+u['Partial'],u[0],u[None],sum(p.lustre!='YesLustre' and p.pre is not None for p in z))
        g=groups(a,lambda p:p.batch)
        print('six equal %.3f'%(100*mean(rate(row) for row in g.values())))
        for flag in [True,False]:
            b=[p for p in a if dull(p)==flag and p.mass is not None]
            c=[p for p in b if p.ratio is not None]
            print('dull',flag,'mass N median, edge N mean',len(b),median(p.mass for p in b),len(c),round(mean(p.ratio for p in c),3))
    for t in ('MIS5','MIS3'):
        a,b=data['MIS4'],data[t]
        print('4 minus',t,'codes rising',sum(rate([p for p in a if p.batch==k])>rate([p for p in b if p.batch==k]) for k in codes))
        for label,key in [('code',lambda p:p.batch),('code-class',lambda p:(p.batch,p.kind))]:
            print(label,'common cells, sum min N, difference points',*standard(a,b,key))
    for size in (.25,.5,1.):
        a=[p for p in data['MIS4'] if None not in (p.x,p.y,p.z)]
        for shift in (0.,.5):
            def cell(p):
                return (p.kind,)+tuple(floor(v/size+shift) for v in (p.x,p.y,p.z))
            print('MIS4 spatial-class',size,shift,len(a),*standard([p for p in a if p.batch==main],
                                                                  [p for p in a if p.batch!=main],cell))
if __name__=='__main__':
    run(read(Path(argv[1])))
