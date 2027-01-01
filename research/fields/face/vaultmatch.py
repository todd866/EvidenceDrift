"""Rejoin all regional replication symbols to public discovery probabilities."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from math import log10
import re
import sys
import pymupdf
from replication import decode, inputs
from vaultlookup import lookup


def read(root):
    paper = (root/"PMC10654897.1.txt").read_bytes()
    assert sha256(paper).hexdigest()=="59ec34661372309de0a428edb4b51512f2bd45f81e83c3a3ec33c7ee6b34b38b"
    assert b"rs3822730\tFgf10" in paper and b"rs3822730 near FGF10" in paper
    for name,file in [('supp.pdf','vault.pdf'),('data.pdf','data.pdf')]:
        assert sha256((root/file).read_bytes()).hexdigest()==inputs[name][1]
    with pymupdf.open(root/'vault.pdf') as doc:
        table = " ".join(doc[8].get_text().split())
    rows = {r.split()[0]:r.split() for r in re.split("(?=rs[0-9])",table)[1:]}
    with pymupdf.open(root/'data.pdf') as doc:
        pairs = {re.search(r"rs\d+",p.get_text())[0]:decode(p) for p in list(doc)[2:]}
    assert rows.keys()==pairs.keys() and len(rows)==30
    def load(j):
        markers = {rs:(r[1],int(r[2]),set(r[3:5]),None)
                   for rs,r in rows.items() if j in pairs[rs][0] or rs in FGF}
        seg,study,values = lookup(root,markers,j)
        assert j==seg and values.keys()==markers.keys()
        return values
    with ThreadPoolExecutor(max_workers=5) as pool:
        values = dict(enumerate(pool.map(load,range(1,16)),1))
    out = {}
    for rs,(hits,stars) in pairs.items():
        s = {j:(-log10(values[j][rs]),int(j in stars)) for j in sorted(hits)}
        assert all(p> -log10(5e-8) for p,_ in s.values())
        r = rows[rs]
        assert max(s,key=lambda j:s[j][0])==int(r[7]),rs
        assert abs(s[int(r[7])][0]-float(r[8]))<.006,rs
        assert bool(stars)==(r[10]=='TRUE')
        out[rs]=s
    assert sum(map(len,out.values()))==108
    for rs,gene in FGF.items():
        assert gene in " ".join(rows[rs][11:])
        full = [values[j][rs] for j in range(1,16)]
        assert {j for j,p in enumerate(full,1) if p<5e-8}==pairs[rs][0]
        print(rs,gene,*rows[rs][1:5],"p in segment order",*(f"{p:.6g}" for p in full))
    return out


FGF = {'rs1351637':'FGF10','rs3822730':'FGF18'}


def compare(s,group,exclude):
    # Strongest in group, closest comparator in discovery strength.
    a = group & s.keys()
    b = s.keys()-group-exclude
    if not a or not b:
        return None
    i = min(a,key=lambda j:(-s[j][0],j))
    j = min(b,key=lambda j:(abs(s[i][0]-s[j][0]),j))
    return i,j,s[i][0]-s[j][0],s[i][1],s[j][1]


def audit(data):
    for group,exclude in [({5,11},set()),({5,11},{1}),({5,10,11,12},{1})]:
        rows=[]
        print("target",sorted(group),"exclude",sorted(exclude))
        for r,s in data.items():
            row=compare(s,group,exclude)
            if row:
                rows.append(row)
                i,j,d,a,b=row
                print(r,i,j,f"{d:.3f}",a,b)
        for tol in (1,float("inf")):
            options = []
            for s in data.values():
                contrasts=[s[j][1]-s[i][1] for i in s.keys() & group
                           for j in s.keys()-group-exclude if abs(s[j][0]-s[i][0])<=tol]
                if contrasts:
                    options.append(contrasts)
            print("any pair tolerance",tol,"markers min max comparator excess",len(options),
                  sum(map(min,options)),sum(map(max,options)))
        for key,subset in [('all',rows),('within10',[x for x in rows if abs(x[2])<=1]),
                           ('target_stronger',[x for x in rows if x[2]>=0])]:
            print(key,len(subset),"00 01 10 11",
                  *[sum(2*a+b==v for _,_,_,a,b in subset) for v in range(4)])


if __name__=='__main__':
    data=read(Path(sys.argv[1]))
    for r,s in data.items():
        print(r,*(f"{j}:{p:.3f}:{y}" for j,(p,y) in s.items()))
    audit(data)
