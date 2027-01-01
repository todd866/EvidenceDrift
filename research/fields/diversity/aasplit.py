"""Invert bulk carbon and nitrogen requirements at fixed protein shares."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from aasource import parse, aquatic

def inputs(path):
    data,_=parse(path)
    lines=Path(path).read_text().split('Table 2 Results of stable isotope analyses')[1].split('Table 3 Quantitative')[0]
    rows=[line.replace('−','-').split('\t') for line in lines.splitlines() if line.startswith('BK3-')]
    groups=[]
    for names in [('Equus','Cervus'),('Saiga',),('Mammuthus',),('Lepus',)]:
        groups.append(np.array([[float(r[7]),float(r[8])] for r in rows if r[1].startswith(names)]))
    assert list(map(len,groups))==[4,6,1,1]
    people=[(r[0],float(r[7]),float(r[8]),round(data[r[0]][2]-data[r[0]][1],2)) for r in rows if r[1]=='Homo sapiens']
    controls=[(r[0],float(r[7]),float(r[8]),round(data[r[0]][2]-data[r[0]][1],2)) for r in rows if 'Canis' in r[1] or 'Vulpes' in r[1] or 'Alopex' in r[1]]
    assert len(controls)==6
    return np.vstack(groups),np.array([a.mean(axis=0) for a in groups]),people,controls

def ceiling(plants,meats,p,m,target,sign=1):
    # Weights are fractions of total protein. Carbon target excludes aquatic input.
    n=len(plants)
    sources=np.vstack((plants,meats))
    eq=[np.arange(len(sources))<n,np.arange(len(sources))>=n]
    rhs=[p,m]
    if target is not None:
        eq.append(sources[:,0])
        rhs.append(target)
    result=linprog(-sign*sources[:,1],A_eq=eq,b_eq=rhs,method='highs')
    if result.status==2:
        return None
    assert result.success
    return -sign*result.fun

def report(path):
    plants,raw,people,controls=inputs(path)
    print('prey means before enrichment')
    print(raw.round(3))
    print('sample / mammoth % of total if 40-50% of land meat and no aquatic / at 20% land meat')
    for k,c,n,g in people:
        m=(g+.8)/7.6
        print(k,round(40*m,2),round(50*m,2),8,10)
    print('sample / observed N / land N upper bound before carbon / min aquatic endpoint if no meat, free C / land range with carbon or meat share >1')
    for k,c,n,g in people+controls:
        m=(g+.8)/7.6
        cap=12.6+3.8*m
        top=ceiling(plants,raw+[1.1,3.8],1-m,m,c) if 0<=m<=1 else None
        print(k,n,round(cap,3),round(12.6+(n-12.6)*19.4/(g+.8),3) if n>cap else '-',
              'outside' if top is None else (round(ceiling(plants,raw+[1.1,3.8],1-m,m,c,-1),3),round(top,3)))
    for case in ['central','high enrichment','without ivory','individual prey']:
        meats=(plants if case=='individual prey' else raw)+[1.1,4.9 if case=='high enrichment' else 3.8]
        proxies=plants
        if case=='without ivory':
            proxies=np.delete(plants,10,axis=0)
            meats=np.delete(meats,2,axis=0)
        print(case)
        print('sample / observed N / max N land meat only / max N land mixed / plant N floor no fish / aquatic N floor at 20% land meat (free C, -19, -23)')
        for k,c,n,g in people:
            m=(g+.8)/7.6
            a=aquatic(g,.2)
            bounds=[ceiling(proxies,meats,0,1,c),ceiling(proxies,meats,1-m,m,c),
                    (n-m*meats[:,1].max())/(1-m)]
            for ac in (None,-19,-23):
                top=ceiling(proxies,meats,.8-a,.2,None if ac is None else c-ac*a)
                bounds.append(None if top is None else (n-top)/a)
            print(k,n,*['infeasible' if x is None else round(x,3) for x in bounds])

if __name__=='__main__':report(sys.argv[1])
