"""miRBiT ST3, source cohorts, and eight marker ranks. See BREASTCOLD.md."""
import gzip,csv,io,zipfile,re,sys,hashlib
from collections import Counter,defaultdict
from decimal import Decimal
for path,pin in zip(sys.argv[1:],[
"17c1306181b42350bdc560bead8c9f71639cdbcf426de7ad8a444b52763eee2f",
"822c58065e22a5f463d6efc50abc05b8c8e8d977365c38744c9b6bbe0d4ad483",
"ff31378e5cdde4fb28a5ee801ee0f0091872f5673676a660abf9aaa749881da7",
"e464d908b9abb37c62234587b220e1aabed6d3e97b6d9b94445232702d2c18af"],strict=True):
    with open(path,"rb") as f:assert hashlib.file_digest(f,"sha256").hexdigest()==pin
z=zipfile.ZipFile(sys.argv[3])
def data(path,i):
    m={k:(Decimal(p),int(c=="cancer")) for k,p,q,c,t in list(csv.reader(io.StringIO(z.read(f"ST{i}.csv").decode())))[1:]}
    with gzip.open(path,"rt") as f:
        for line in f:
            v=line.strip().replace('"','').split("\t")[1:]
            if line.startswith("!Sample_geo_accession"):ids=v
            if line.startswith("!Sample_title"):title=v
            if line.startswith("!Sample_characteristics") and v[0].startswith(('diagnosis:','disease state:')):labels=[x.split(": ")[1] for x in v]
            if line.startswith("!Sample_supplementary_file"):
                d={}
                for a,u,l,t in zip(ids,v,labels,title,strict=True):
                    if a not in m:continue
                    k=re.search(r"_(SH[A-Z0-9]+_Cell[1-4])_",u)[1]
                    assert k not in d
                    d[k]=(l,*m[a],t.split(':')[0],u.split(k)[1].split('_1Color')[0])
                return d
a,b=data(sys.argv[1],2),data(sys.argv[2],3)

assert len(a)==16190 and len(b)==4016
names=['4258','4730','663a','1228-5p','6787-5p','6800-5p','1469','1268a']
lookup={l.split("\t")[0]:l.strip().split("\t")[2][8:] for l in open(sys.argv[4]) if l.startswith("MIMAT") and l.strip().split("\t")[2][8:] in names}
assert len(lookup)==8
values={}
with gzip.open(sys.argv[2],"rt") as f:
    for line in f:
        if line.startswith("!Sample_geo_accession"):ids=line.strip().replace('"','').split("\t")[1:]
        if line.startswith("!Sample_supplementary_file"):
            keys=[re.search(r"_(SH[A-Z0-9]+_Cell[1-4])_",u)[1] for u in line.split("\t")[1:]]
        if line.startswith("!series_matrix_table_begin"):
            assert next(f).strip().replace('"','').split("\t")[1:]==ids
        if not line.startswith('"MIMAT'):continue
        probe,_,row=line.partition("\t")
        if probe.strip('"') in lookup:
            values[lookup[probe.strip('"')]]=row.strip().split("\t")
calls=defaultdict(Counter)
rules=defaultdict(Counter)
patterns=defaultdict(Counter)
assert len(keys)==len(set(keys))==4113
for j,k in enumerate(keys):
    if k not in b:continue
    label,p,c,t,_=b[k]
    assert label=={'TR_B':'breast cancer','TS_B':'breast cancer','TR_N':'non-cancer','TS_N':'non-cancer','TS_G':'benign breast disease'}[t]
    calls[t,k in a][c]+=1
    v=[values[n][j] for n in names]
    if 'null' in v:
        rules[t]['missing']+=1
        continue
    pattern=tuple(int(Decimal(x)>Decimal(y)) for x,y in zip(v[::2],v[1::2]))
    patterns[t][pattern]+=1
    rules[t].update(i for i,x in enumerate(pattern) if x)
for t in sorted(rules):
    print(t,calls[t,True],calls[t,False],rules[t],patterns[t].most_common(2))
def auc(groups,controls):
    def scores(tags):return Counter(p for l,p,c,t,d in b.values() if t in tags)
    x,y=scores(groups),scores(controls)
    return sum(nx*ny*((i>j)+0.5*(i==j)) for i,nx in x.items() for j,ny in y.items())/(x.total()*y.total())
for cases in (['TR_B'],['TS_B'],['TR_B','TS_B']):
    print(cases,auc(cases,['TR_N','TS_N']),auc(cases,['TS_G']))
assert calls['TS_B',True]=={1:544,0:1} and calls['TS_B',False]=={1:656,0:4}
assert not calls['TR_B',True] and calls['TR_B',False]=={0:74}
print("shared gap, within TS_B gap, mix term",544/545-656/734,544/545-656/660,656/660-656/734)
