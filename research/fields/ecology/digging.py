import xml.etree.ElementTree as ET
import zipfile,io,hashlib
def read(raw):
    if hashlib.sha256(raw).hexdigest() != '9940627f572dc925840f7a52325a1ccb1fea5c40c3ac58340ff0aa8fb2d268d1':
        raise ValueError("Check workbook version")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        strings = [''.join(s.itertext()) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        rows = []
        for row in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).findall('.//{*}row'):
            d = {}
            for c in row.findall('{*}c'):
                val = c.findtext('{*}v')
                if val is not None:
                    d[c.get('r')[0]] = strings[int(val)] if c.get('t')=='s' else float(val)
            rows.append(d)
    return rows

from math import radians, asin, sin, cos, sqrt, inf
from statistics import median, mean
from itertools import product
import sys


def km(a,b):
    lat,lon = radians(a['B']-b['B']),radians(a['C']-b['C'])
    h = sin(lat/2)**2 + cos(radians(a['B']))*cos(radians(b['B']))*sin(lon/2)**2
    return 12742*asin(sqrt(h))


def pairs(rows,region,key='U'):
    autumn,spring = ([p for p in rows if p['G']==s and p['H']==region]
                     for s in ('Autumn','Spring'))
    return [(km(a,b)/2,min(a[key],b[key])*25/4.184,a['A'],b['A'])
            for a,b in product(autumn,spring)]


def best(edges):
    return max((e[1] for e in edges),default=0)


def robust(edges):
    # Minimum attainable optimum after any one observed plot is deleted.
    if not edges:
        return 0
    _,_,a,b=max(edges,key=lambda e:e[1])
    return min(best(e for e in edges if e[i]!=p) for i,p in [(2,a),(3,b)])


def match(edges):
    # Maximum number of pairs with no shared plots (not separate territories).
    graph={}
    for _,_,x,y in edges:
        graph.setdefault(x,[]).append(y)
    owner={}
    def add(x,seen):
        for y in graph[x]:
            if y not in seen:
                seen.add(y)
                if y not in owner or add(owner[y],seen):
                    owner[y]=x
                    return True
        return False
    return sum(add(x,set()) for x in graph)


def workbook(archive):
    with zipfile.ZipFile(archive) as z:
        name,=[n for n in z.namelist() if n.endswith('USOdata.xlsx')]
        return read(z.read(name))[1:]


if __name__=='__main__':
    print("# Derived from Elzanne Singels (2025), https://doi.org/10.17632/kf7ftjrrhx.3")
    print("# https://creativecommons.org/licenses/by/4.0/ — new spatial and deletion summaries.")
    rows=workbook(sys.argv[1])
    for reg in ('South','West','Southeast'):
        print(reg)
        for season in ('Autumn','Spring'):
            group=[p for p in rows if p['H']==reg and p['G']==season]
            u=sorted([p['U'] for p in group],reverse=True)
            print(season,sorted({int(p['D']) for p in group}),len(u),
                  'zeros',u.count(0),'median/mean kJ/m2, top three share',
                  *(round(x,3) for x in (median(u),mean(u),sum(u[:3])/sum(u))))
        raw,adj=(pairs(rows,reg,k) for k in 'UV')
        print('radius_km pairs best_kcal discounted_best worst_deletion disjoint_pairs_at_141_500_1000')
        for r in (1,2.5,5,7,10,20,inf):
            legal=[e for e in raw if e[0]<=r]
            print(r,len(legal),round(best(legal),2),round(best(e for e in adj if e[0]<=r),2),
                  round(robust(legal),2),*[match(e for e in legal if e[1]>=t) for t in (141,500,1000)])
        print('first radius for 1000 kcal',round(min((e[0] for e in raw if e[1]>=1000),default=inf),4))
        high=[e for e in raw if e[0]<=7 and e[1]>=500]
        print('at 7 km and 500 kcal, pairs and distinct autumn/spring plots',
              len(high),len({e[2] for e in high}),len({e[3] for e in high}))
