"""Table 1 response rows keyed by reference, paired with Figure 3 by author/year.
Counts are events and total in each plotted column. Verify Table 1 with optional JATS.
"""
from math import sqrt, log, exp, isclose
import sys
import xml.etree.ElementTree as ET

data = {
    16:('sham','tACS',31,49,13,46), 49:('sham','tDCS',27,30,24,29),
    17:('sham','tACS',22,33,11,33), 54:('sham','VNS',20,112,8,110),
    48:('sham','tDCS',35,40,23,40), 13:('sham','tDCS',47,73,45,73),
    45:('HUL ECT','BT ECT',34,45,35,46), 39:('sham','taVNS',64,69,0,91),
    14:('sham','tDCS',44,87,29,86), 36:('HUL ECT','BF ECT',39,50,40,50),
    57:('sham','tDCS',26,60,5,60), 52:('LUL ECT','BT ECT',20,29,19,27)}
if len(sys.argv)>1:
    doc=ET.parse(sys.argv[1])
    found={}
    for row in doc.find('.//table-wrap').findall('.//tr'):
        cells=[''.join(c.itertext()).strip() for c in row]
        if '①' in cells[-1]:
            ref=int(cells[0].split('(')[-1].split(')')[0])
            assert ref not in found
            found[ref]=tuple(cells[2:4])
    assert found=={i:r[:2] for i,r in data.items()}

def components(rows):
    groups=[]
    for a,b,*_ in rows:
        edge={a,b}
        for g in groups.copy():
            if edge & g:
                edge |= g
                groups.remove(g)
        groups.append(edge)
    return sorted(map(sorted,groups))

def meta(rows):
    # Half-cell correction only when a cell is zero. DL with MH centre for Q.
    logs=[]; weights=[]; num=den=0
    for _,_,a,n,c,m in rows:
        b,d=n-a,m-c
        if min(a,b,c,d)==0:
            a,b,c,d=(z+.5 for z in (a,b,c,d))
        num+=a*d/(a+b+c+d)
        den+=b*c/(a+b+c+d)
        logs.append(log(a*d/(b*c)))
        weights.append(1/(1/a+1/b+1/c+1/d))
    q=sum(w*(x-log(num/den))**2 for w,x in zip(weights,logs))
    tau=max(0,(q-len(rows)+1)/(sum(weights)-sum(w*w for w in weights)/sum(weights))) if len(rows)>1 else 0
    w=[1/(1/v+tau) for v in weights]
    center=sum(v*x for v,x in zip(w,logs))/sum(w)
    radius=1.96/sqrt(sum(w))
    return exp(center),exp(center-radius),exp(center+radius),q,tau

def totals(rows):
    return tuple(sum(r[j] for r in rows) for j in range(2,6))

rows=list(data.values())
assert totals(rows)==(409,677,252,691)
parts=components(rows)
assert list(map(len,parts))==[4,5]
print('components',parts,'unlinked pairs',len(parts[0])*len(parts[1]))
print('after removing Rong',components([r for i,r in data.items() if i!=39]))
assert [i for i,r in data.items() if sum(r[3::2])==59]==[49]
assert sum(r[3]+r[5] for i,r in data.items() if r[1]=='tDCS' and i!=49)==519
sham=[r for r in rows if 'sham' in r]
print('active comparator counts',totals([r for r in rows if r not in sham]))
print('Rong plotted',meta([data[39]]))
print('Rong week four',meta([('sham','taVNS',24,88,0,60)]))
for label,group in [('all',rows),('without Rong',[r for r in rows if r!=data[39]]),
                    ('sham without Rong',[r for r in sham if r!=data[39]])]:
    print(label,totals(group),meta(group))
assert all(isclose(a,b,abs_tol=.005) for a,b in zip(meta(rows),(2.78,1.50,5.16,51.97,.88)))
assert isclose(meta([data[39]])[0],2146.09,abs_tol=.005)
assert totals([r for r in rows if r not in sham])==(93,124,94,123)
