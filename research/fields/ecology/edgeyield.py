"""Aggregate comparison of Wilkins et al., PLOS ONE 2017, S4 and S5."""
from collections import defaultdict, namedtuple
from math import log,exp,isclose
from statistics import mean,median
from pathlib import Path
import sys
import openpyxl

Piece=namedtuple('Piece','mass edge kind complete batch')
stages=('MIS5','MIS4','MIS3')
stones=('Quartzite','Silcrete','Quartz','ChertOrChal')

def read(path):
    s=openpyxl.load_workbook(path/'s4.xlsx',read_only=True,data_only=True)
    ref={(k,m,t):v for k,m,var,t,v,*_ in s['Table I'].values if var=='Edge Length to Mass EL/M'}
    s.close()
    s=openpyxl.load_workbook(path/'s5.xlsx',read_only=True,data_only=True)
    rows=s['Raw Data'].values
    head=next(rows)
    ix=[head.index(k) for k in ('MIS','RawMaterialSimple','Mass','Edge Length EL',
        'Edge Length to Mass EL/M','LithicArtifactClass','Completeness','Researcher')]
    data=defaultdict(list)
    totals=defaultdict(int)
    for row in rows:
        stage,k,m,e,q,kind,c,b=(row[i] for i in ix)
        if stage not in stages or k not in stones:
            continue
        totals[k,stage]+=1
        if q is None:
            continue
        assert m>0 and e>0 and isclose(e/m,q,rel_tol=1e-7)
        data[k,stage].append(Piece(m,e,kind,c,b))
    s.close()
    for (k,t),g in data.items():
        assert len(g)==ref[k,t,'N']
        assert abs(mean(p.edge/p.mass for p in g)-ref[k,t,'Mean'])<1e-6
    assert len(data)==12
    return data,totals

def logmean(g,fun):
    return mean(log(fun(p)) for p in g)

def parts(a,b):
    dm=logmean(a,lambda p:p.mass)-logmean(b,lambda p:p.mass)
    de=logmean(a,lambda p:p.edge)-logmean(b,lambda p:p.edge)
    return exp(de-dm),exp(-2*dm/3),exp(de-dm/3)

def slope(groups):
    xx=xy=0
    for g in groups:
        x=logmean(g,lambda p:p.mass)
        y=logmean(g,lambda p:p.edge)
        for p in g:
            dx=log(p.mass)-x
            xx+=dx*dx
            xy+=dx*(log(p.edge)-y)
    return xy/xx

def matched(a,b,batch=False,factor=1.05,restrict=False):
    # Each MIS4 piece gets one comparison against its eligible reference mean.
    gaps=[]
    used=set()
    for p in a:
        peers=[i for i,q in enumerate(b) if p.mass<=factor*q.mass and q.mass<=factor*p.mass
               and (not batch or (p.batch is not None and p.batch==q.batch))]
        if restrict and not any(p.batch is not None and p.batch==b[i].batch for i in peers):
            continue
        if peers:
            used.update(peers)
            gaps.append(log(p.edge)-mean(log(b[i].edge) for i in peers))
    return len(gaps),len(used),('%.3f'%exp(mean(gaps)) if gaps else 'NA')

def run(path):
    data,totals=read(path)
    print('stage, measured, material rows, median mass, mean ratio, pooled ratio, pooled ratio flakes/blades')
    for k in stones:
        groups=[data[k,t] for t in stages]
        print(k,'within-stage log slope %.4f'%slope(groups))
        for t,g in zip(stages,groups):
            f=[p for p in g if p.kind in ('FlakeFlakeFrag','BladeBladeFrag')]
            print(t,len(g),totals[k,t],'%.3f %.3f %.3f %.3f'%(median(p.mass for p in g),
                  mean(p.edge/p.mass for p in g),sum(p.edge for p in g)/sum(p.mass for p in g),
                  sum(p.edge for p in f)/sum(p.mass for p in f)))
        for t in ('MIS5','MIS3'):
            a,b=data[k,'MIS4'],data[k,t]
            print('4 vs',t,'geometric ratio, size, remaining','%.3f %.3f %.3f'%parts(a,b))
            print('remaining at fitted slope %.3f'%(parts(a,b)[0]/parts(a,b)[1]**(1.5*(1-slope(groups)))))
            for factor in (1.01,1.05,1.1):
                print('factor',factor,'common focal subset',*matched(a,b,False,factor,True),
                      'same code',*matched(a,b,True,factor))
            for subset in ('all','flakes/blades','complete flakes/blades'):
                def keep(p):
                    return subset=='all' or (p.kind in ('FlakeFlakeFrag','BladeBladeFrag')
                             and (subset=='flakes/blades' or p.complete=='Complete'))
                u,v=[list(filter(keep,g)) for g in (a,b)]
                print(subset,len(u),len(v),'matched',*matched(u,v),'same recording code',*matched(u,v,True))
if __name__=='__main__':
    run(Path(sys.argv[1]))
