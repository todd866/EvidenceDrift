"""Cross-check nearby craniofacial associations against phased reference panels."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from statistics import median
import sys
import re
import pymupdf
from pyliftover import LiftOver
from orbitvault import read, anatomy, passed, EYE, VAULT, cols
from phasecheck import panels, chromosome, fetch, ld
from vaultjoin import extract, pins, nearest


def data(root):
    for name,pin in dict(pins,**{'reverse.gz':'14a712e8e147d9fc8e9d87d51977b46f6f8ddb93efbe5d0843d86b6205f587b1'}).items():
        assert sha256((root/name).read_bytes()).hexdigest()==pin
    a,b,_=read(root)
    d,s=extract(root)
    assert len(d)==78 and len(s)==30
    with pymupdf.open(root/'vault.pdf') as doc:
        table=' '.join(doc[8].get_text().split())
    alleles={r:{a,b} for r,a,b in re.findall(r'(rs\d+) \d+ \d+ ([ACGT]) ([ACGT]) ',table)}
    inv=LiftOver(str(root/'reverse.gz'))
    leads={}
    pairs=[]
    for c,x,r,seg,repl in s:
        ((cc,y,strand,_),)=inv.convert_coordinate('chr'+c,x-1)
        assert cc=='chr'+c and strand=='+'
        leads[r]=(c,y+1,alleles[r],nearest(d,c,x)[0])
        for u,v in zip(a,b):
            if str(u[0])==c and abs(u[1]-y-1)<=50000:
                if r==u[2]:
                    assert u[1]==y+1 and set(u[7:9])==alleles[r]
                pairs.append((r,u,v))
    return leads,pairs


def phased(leads,chosen):
    labels={k:p.decode() for k,p,*_ in [s.split() for s in
            fetch('integrated_call_samples_v3.20130502.ALL.panel').splitlines()[1:]]}
    assert set(labels.values())==panels
    bychrom={}
    for r,x,y in chosen:
        c,p,al,_=leads[r]
        group=bychrom.setdefault(c,{})
        group[r]=(p,al)
        group[x[2]]=(x[1],set(x[7:9]))
    def load(c):
        al={}
        group=bychrom[c]
        calls=chromosome(c,[(pos,k) for k,(pos,_) in group.items()],labels,al)
        assert all(set(al[k])==group[k][1] for k in calls)
        return calls
    with ThreadPoolExecutor(max_workers=3) as pool:
        return {k:v for part in pool.map(load,bychrom) for k,v in part.items()}


def report(leads,pairs):
    print("window_bp pairs leads leads_with_three leads_direct")
    for w in [0,2500,10000,25000,50000]:
        rows=[(r,x,y) for r,x,y in pairs if abs(x[1]-leads[r][1])<=w]
        print(w,len(rows),len({r for r,x,y in rows}),
              *(len({r for r,x,y in rows if passed(y,direct)}) for direct in (False,True)))
    chosen=[row for row in pairs if passed(row[2],False) or leads[row[0]][0] in ('5','9')
            or row[0]==row[1][2]]
    from contextlib import redirect_stdout
    from io import StringIO
    buf=StringIO()
    with redirect_stdout(buf):
        calls=phased(leads,chosen)
    for line in sorted(buf.getvalue().splitlines()):
        print(line)
    print("vault marker, face marker, bp offset, nearest skull bp, primary, nlabels, eye, anterior, adjusted tests, direct flags, LD panels min median max >=.8 >=.9")
    for r,x,y in chosen:
        k=x[2]
        print(r,k,x[1]-leads[r][1],leads[r][3],x[11],len(anatomy(x)),
              int(EYE in anatomy(x)),int(VAULT in anatomy(x)),
              *(f"{y[j+5]:.5g}" if y[j+5]!=None else '-' for j in cols),
              ''.join(str(int(y[j+2])) for j in cols),end=' ')
        if r not in calls or k not in calls:
            print("unresolved")
            continue
        v=[t for p in sorted(panels) if (t:=ld(calls[r][p],calls[k][p])) is not None]
        print(len(v),*(f"{a:.5f}" for a in (min(v),median(v),max(v))),
              sum(a>=.8 for a in v),sum(a>=.9 for a in v))




from vaultlookup import BASE,get,linear,lines
def coverage(root,j):
    study='GCST'+str(90270326+j)
    url=f'{BASE}/{study}/harmonised/{study}.h.tsv.gz'
    pos=28086641
    addr=linear(get(root,url+'.tbi'))['12'][(pos-1)//16384]
    cells=[line.split() for line in lines(get(root,url,addr>>16),addr%65536)]
    positions=[int(x[1]) for x in cells if x[0]==b'12']
    assert min(positions)<pos<max(positions)
    return sum(int(x[1])==pos and x[0]==b'12' for x in cells)
def regions(root,pairs):
    from vaultlookup import lookup
    lift=LiftOver(str(root/'chain.gz'))
    markers={}
    for r,x,y in pairs:
        if x[0] in (5,9) or passed(y,True):
            if x[2]=="rs10843092":
                continue  # absent from harmonised whole-vault range
            ((c,pos,strand,_),)=lift.convert_coordinate('chr'+str(x[0]),x[1]-1)
            assert c=='chr'+str(x[0]) and strand=='+'
            markers[x[2]]=(str(x[0]),pos+1,set(x[7:9]),y[17])
    print("segment scans for all nearby chr5 and chr9 leads plus direct triple passes except rs10843092")
    def load(j):
        assert coverage(root,j)==0
        return lookup(root,markers,j)
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows={j:v for j,_,v in pool.map(load,range(1,16))}
    for k in markers:
        p=[rows[j][k] for j in range(1,16)]
        assert abs(p[0]/markers[k][3]-1)<1e-6
        print(k,p.index(min(p))+1,*(f"{v:.6g}" for v in p))

def heel(root,leads,pairs):
    import gzip
    from hashlib import file_digest
    with (root/'heel.gz').open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()=='bb5fa6e079a06f9129ae37f94f11f1feb90bb04f995f3c4544a4e6ac3f8fc4ac'
    want={r:(c,p,a) for r,(c,p,a,_) in leads.items()}
    for _,x,y in pairs:
        if x[0] in (5,9) or passed(y,True):
            want[x[2]]=(str(x[0]),x[1],set(x[7:9]))
    ids={k.encode() for k in want}
    results={}
    with gzip.open(root/'heel.gz','rb') as f:
        assert f.readline().split()[-3:]==[b'P.I',b'P.NI',b'N']
        for line in f:
            if line.split(b'\t',2)[1] not in ids:
                continue
            _,k,c,pos,a,b,_,info,_,_,_,pi,pni,n=line.decode().split()
            assert k not in results and want[k]==(c,int(pos),{a,b})
            results[k]=(pni,pi,info,n)
    print("heel ID P.NI P.I INFO N")
    for k in sorted(want):
        print(k,*results.get(k,('absent',)))


if __name__=="__main__":
    path=Path(sys.argv[1])
    leads,pairs=data(path)
    regions(path,pairs)
    report(leads,pairs)
    heel(path,leads,pairs)
