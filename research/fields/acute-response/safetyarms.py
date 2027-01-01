"""Chai et al. Figures 3, 5 and 6C. Aggregate counts only."""
from math import exp, sqrt
from itertools import combinations
from pathlib import Path
from urllib.request import urlopen
import xml.etree.ElementTree as ET
import sys

# Figure 5. Events, total, events, total in plotted order.
forest={'Huang':(3,30,2,29),'Rush':(15,24,10,23),'Li':(0,36,0,36),
        'Luo':(1,28,0,29),'Dominiak':(10,45,14,46),'Tan':(10,35,14,35),
        'Zhao':(1,29,3,27)}
ect=['Li','Dominiak','Tan','Zhao']
# Figure 6C. A multi-arm study may contribute to multiple edges.
links=[('BT','LUL',72),('LUL','HUL',72),('BT','HUL',142),
       ('LUL','tACS',56),('BT','sham',59),('tACS','sham',57),('tDCS','sham',47)]

def mh(keys):
    # Mantel-Haenszel odds ratio and Robins-Breslow-Greenland variance.
    r=s=p=q=t=0.
    for key in keys:
        a,n,c,m=forest[key]
        b,d=n-a,m-c
        if a+c==0 or b+d==0:
            continue
        if min(a,b,c,d)==0:
            a,b,c,d=(z+.5 for z in (a,b,c,d))
        total=a+b+c+d
        R,S=a*d/total,b*c/total
        P,Q=(a+d)/total,(b+c)/total
        r+=R
        s+=S
        p+=P*R
        q+=P*S+Q*R
        t+=Q*S
    se=sqrt((p/r**2+q/(r*s)+t/s**2)/2)
    return r/s, r/s*exp(-1.96*se),r/s*exp(1.96*se)

def totals(keys):
    return tuple(map(sum,zip(*(forest[k] for k in keys))))

def or_ci(a,n,c,m):
    b,d=n-a,m-c
    z=1.96*sqrt(1/a+1/b+1/c+1/d)
    return tuple(round(a*d/(b*c)*exp(u),2) for u in (0,-z,z))

assert totals(forest)==(40,227,43,225)
assert totals(ect)==(21,145,31,144)
for group in (forest,ect,['Huang','Rush','Luo'],['Huang','Luo']):
    print(list(group),totals(group),mh(group))
print('Rush plotted and primary',or_ci(20,112,8,110),or_ci(17,112,11,110))
assert [a for a in range(113) if round(100*a/112,1)==15.2]==[17]
assert [a for a in range(111) if round(100*a/110,1)==10.0]==[11]
edges={frozenset([a,b]) for a,b,n in links}
nodes=set.union(*(set(e) for e in edges))
triangles=[v for v in combinations(sorted(nodes),3)
           if all(frozenset(pair) in edges for pair in combinations(v,2))]
print('triangles',triangles)
assert triangles==[('BT','HUL','LUL')]
assert len(edges)-len(nodes)+1==2

url='https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/xml/nlm'
xml=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(url,timeout=30).read()
doc=ET.fromstring(xml)
refs={}
flagged={}
for row in doc.find('.//table-wrap').findall('.//tr'):
    cells=[''.join(c.itertext()).strip() for c in row]
    if cells[0] and row[0].find('xref') is not None:
        name=cells[0].split(",")[0].split()[-1]
        name={'Jiong':'Luo','Chunhui':'Huang','Xin':'Zhao','Pei':'Tan','Wei':'Li'}.get(name,name)
        refs[name]=row[0].find('xref').attrib['rid']
        if '③' in cells[-1]:
            flagged[name]=cells[2:4]
print(flagged)
assert refs['Kang']==refs['Rush']=='B54'
assert set(flagged)==set(ect+['Huang','Luo','Wu'])
assert all(all(x.endswith('ECT') for x in flagged[k]) for k in ect)
assert flagged['Wu']==['sham','tDCS']
assert flagged['Huang']==['sham','tDCS'] and flagged['Luo']==['sham','tACS']
def reftext(ref):
    return ' '.join(' '.join(doc.find(f".//ref[@id='{ref}']").itertext()).split()).lower()

assert 'kang' in reftext('B54') and '10.1001/jamanetworkopen.2026.17336' in reftext('B54')
assert 'alternating current' in reftext('B57')
assert tuple(round(z,2) for z in mh(forest))==(.88,.52,1.49)
assert tuple(round(z,2) for z in mh(['Huang','Luo']))==(1.85,.37,9.15)
