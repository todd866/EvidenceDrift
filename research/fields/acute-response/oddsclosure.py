"""Exact feasibility of rounded contrasts. Column relative to row."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import re
import sys
from urllib.request import urlopen
import xml.etree.ElementTree as ET

def read(table):
    lines=[[''.join(c.itertext()).strip() for c in tr] for tr in table.findall('.//tr')]
    names=[r[0] for r in lines[1:]]
    assert names[:-1]==lines[0][1:] and names[-1]=='sham'
    values={}
    for i,line in enumerate(lines[1:]):
        for j in range(i):
            x=line[j+1].split('(')[0].strip()
            assert re.fullmatch(r'-?\d+\.\d\d',x), x
            values[j,i]=F(x)
    return names,values

def audit(table,ratio,margin=F(1,200)):
    names,v=read(table)
    ids=range(len(names))
    lo={e:x-margin for e,x in v.items()}
    hi={e:x+margin for e,x in v.items()}
    if ratio:
        assert min(lo.values())>0
    unit=F(int(ratio))
    op=(lambda a,b:a*b) if ratio else (lambda a,b:a+b)
    inv=(lambda x:1/x) if ratio else (lambda x:-x)
    bad=[]
    for a,b,c in combinations(ids,3):
        if op(lo[a,b],lo[b,c])>hi[a,c] or op(hi[a,b],hi[b,c])<lo[a,c]:
            bad.append({(a,b),(b,c),(a,c)})

    # Upper bound on score[i]/score[j] (or score[i]-score[j]).
    # Every loop must have product >= 1 (or sum >= 0).
    def witness(drop):
        bound={(i,i):unit for i in ids}
        for e in v.keys()-drop:
            i,j=e
            bound[i,j]=hi[e]
            bound[j,i]=inv(lo[e])
        for k in ids:
            for i in ids:
                for j in ids:
                    if (i,k) in bound and (k,j) in bound:
                        z=op(bound[i,k],bound[k,j])
                        bound[i,j]=min(z,bound.get((i,j),z))
                        if i==j and z<unit:
                            return None
        # Small deletion sets here leave connected graphs.
        score=[bound[i,len(names)-1] for i in ids]
        for i,j in v.keys()-drop:
            assert lo[i,j]<=op(score[i],inv(score[j]))<=hi[i,j]
        return score

    for n in range(5):
        ok=[]
        for removed in combinations(v,n):
            drop=set(removed)
            if any(t.isdisjoint(drop) for t in bad):
                continue
            candidate=witness(drop)
            if candidate is not None:
                ok.append((removed,candidate))
        if ok:
            print(len(v),'cells',len(bad),'failed triples',n,'minimum deletions',len(ok),'solutions')
            for removed,s in ok[:3]:
                print([(names[i],names[j],float(v[i,j])) for i,j in removed])
                print('witness relative to sham',list(map(str,s)))
            return len(bad),n,len(ok)
    raise ValueError('search budget exceeded')

if __name__=='__main__':
    src='https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/xml/nlm'
    xml=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(src,timeout=30).read()
    tables=ET.fromstring(xml).findall('.//table-wrap')
    for i in (2,3,4):
        print('Table',i)
        audit(tables[i-1],i!=3)

    # Independent certificate: every repair must hit every failed triangle.
    # The three disjoint triples alone force at least three changed cells.
    names,v=read(tables[1])
    assert names==['BT ECT','HUL ECT','BF ECT','tDCS','LUL ECT','taVNS','tACS','VNS','sham']
    for a,c in ((0,8),(1,6),(2,7)):
        assert (v[a,5]+F(1,200))*(v[5,c]+F(1,200)) < v[a,c]-F(1,200)
    failures=[]
    for a,b,c in combinations(range(9),3):
        x,y,z=[int(1000*v[e]) for e in ((a,b),(b,c),(a,c))]
        if (x+5)*(y+5)<1000*(z-5) or (x-5)*(y-5)>1000*(z+5):
            failures.append({(a,b),(b,c),(a,c)})
    candidates=[r for r in combinations(v,3) if all(not edges.isdisjoint(r) for edges in failures)]
    assert len(failures)==18 and candidates==[((5,6),(5,7),(5,8))]
    # Strict interior witness, independently checked cell by cell.
    scores=[10942,11049,10722,15949,11149,1500000,21249,24649,10000]
    for (a,b),x in v.items():
        if (a,b) not in candidates[0]:
            assert abs(1000*scores[a]-int(1000*x)*scores[b]) < 5*scores[b]
    print('Independent integer checks passed.')
    for margin in (F(49,10000),F(99,10000)):
        print('Sensitivity, margin',float(margin))
        assert audit(tables[1],True,margin)==(18,3,1)
