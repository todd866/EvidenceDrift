"""GSE113740 then GSE137140 compressed matrices. Integer pair certificates."""
from decimal import Decimal
from hashlib import file_digest
import sys, gzip
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching

def read(path, sha, lung=False):
    with open(path,"rb") as f:
        assert file_digest(f,"sha256").hexdigest()==sha
    ids=["MIMAT0022259","MIMAT0005582","MIMAT0031000","MIMAT0003326"]
    rows={}
    with gzip.open(path,"rt") as f:
        for l in f:
            k=l.partition("\t")[0].strip('"')
            if k not in ids+["!Sample_title","!Sample_characteristics_ch1"]: continue
            v=l.strip().replace('"','').split("\t")[1:]
            if k in ids:
                vals=[Decimal(x)*10**14 for x in v]
                assert all(abs(x)<10**16 and x==int(x) for x in vals)
                rows[k]=list(map(int,vals))
            elif k=="!Sample_title":
                label=np.array([x.split(" [")[0] for x in v])
            elif v[0].startswith("Sex: "): sex=np.array(v)
            elif v[0].startswith("age: "): age=np.array(v)
            elif lung and v[0].startswith("disease state: "): label=np.array(v)
    return np.array([rows[k] for k in ids],dtype=np.int64).T*[1,-1,1,1],label,sex,age

def check(x,y,mask=None,surgery=False):
    d=x[:,None,:]-y
    if mask is not None: d=d[mask]
    a=d.clip(min=0).sum(-1)
    b=(-d).clip(min=0).sum(-1)
    print("pairs",a.size)
    for R in (1,2,3,4,8):
        forced=a>R*b
        row=[R,int(forced.sum()),round(float(forced.mean()),5)]
        if surgery:
            possible=csr_matrix(~forced)
            match=maximum_bipartite_matching(possible,perm_type="row")
            # Starting at unmatched posts, alternate possible edges and matched edges.
            # Every possible edge must touch this cover. Its size bounds any matching.
            posts=match<0
            taken=match[~posts]
            assert len(np.unique(taken))==len(taken) and (~forced[taken,~posts]).all()
            while True:
                pres=(~forced[:,posts]).any(1)
                reached=posts.copy()
                reached[~posts]=pres[match[~posts]]
                if np.array_equal(reached,posts): break
                posts=reached
            assert forced[~pres][:,posts].all()
            assert pres.sum()+(~posts).sum()==len(taken)
            row.append(int((match<0).sum()))
        print(*row)
z,g,s,t=read(sys.argv[1],"0f13262626a9583fe12c6fb669f83c126faf182af67b286db124873bdc12106d")
for first,second in [("Non-cancer 1","Non-cancer 2"),("Non-cancer 1","Non-cancer 3"),("HCC","Non-cancer 1")]:
    i,j=g==first,g==second
    assert set(s[i|j])=={"Sex: F","Sex: M"} and all(x[5:].isdigit() for x in t[i|j])
    print(first,second)
    check(z[i],z[j],(s[i,None]==s[j])&(t[i,None]==t[j]))
z,g,s,t=read(sys.argv[2],"e177b8f599763b990137576fbb1a089551f46c228087bfa01b337cd795837708",True)
pre=z[g=="disease state: Lung cancer, pre-operation"]
post=z[g=="disease state: Lung cancer, post-operation"]
assert pre.shape==(1566,4) and post.shape==(180,4)
check(pre,post,surgery=True)
