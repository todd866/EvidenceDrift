"""Look up all vault leads in the heel study and tabulate matched background rates."""
import gzip
from decimal import Decimal as D
from collections import defaultdict
from hashlib import file_digest
from pathlib import Path
import re
import sys
import pymupdf
from pyliftover import LiftOver
from vaultjoin import extract, pins, nearest

cut=D("5e-8")
adj=D(".05")/30


def stratum(c,f,info):
    return c,min(9,int(round(min(f,1-f),6)*20)),sum(info>=v for v in (.8,.95,.99))


def expected(rows):
    assert all(n>0 and 0<=k<=n for k,n in rows)
    return sum(k/n for k,n in rows)


def run(root):
    for name,pin in dict(pins,**{
        'heel.gz':'bb5fa6e079a06f9129ae37f94f11f1feb90bb04f995f3c4544a4e6ac3f8fc4ac',
        'reverse.gz':'14a712e8e147d9fc8e9d87d51977b46f6f8ddb93efbe5d0843d86b6205f587b1'}).items():
        with (root/name).open('rb') as f:
            assert file_digest(f,'sha256').hexdigest()==pin
    d,s=extract(root)
    with pymupdf.open(root/'vault.pdf') as doc:
        alleles={r:{a,b} for r,a,b in re.findall(r'(rs\d+) \d+ \d+ ([ACGT]) ([ACGT]) ',' '.join(doc[8].get_text().split()))}
    rep=Path(__file__).with_name('replication.txt')
    with rep.open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()=='9757052f148cef64737ab7961d6fa81eeee82e036805937bae4751cd6967287e'
    regions={r:(int(seg),list(map(int,re.findall(r'\d+',stars)))) for r,seg,stars in
             re.findall(r'^(rs\d+) (\d+) \[.*?\] \[(.*?)\]',rep.read_text(),re.M)}
    lift=LiftOver(str(root/'reverse.gz'))
    leads={}
    positions=defaultdict(list)
    for c,x,r,seg,repl in s:
        (chrom,y,strand,_),=lift.convert_coordinate('chr'+c,x-1)
        assert chrom=='chr'+c and strand=='+'
        peak,stars=regions[r]
        assert peak==int(seg) and bool(stars)==(repl=='TRUE')
        leads[r]=(c,y+1,peak,peak in stars,nearest(d,c,x)[0])
        positions[c.encode()].append(y+1)
    assert len(leads)==len(alleles)==30
    found={}
    local=defaultdict(lambda:[0,0,0])
    samepos={}
    bg=defaultdict(lambda:[0,0,0])
    ids={r.encode() for r in leads}
    with gzip.open(root/'heel.gz','rb') as f:
        assert f.readline().decode().split()=='SNPID RSID CHR BP EA NEA EAF INFO BETA SE P P.I P.NI N'.split()
        for line in f:
            _,rs,c,pos,ea,nea,freq,info,b,se,p,pi,pni,n=line.split()
            if c not in positions:
                continue
            x=int(pos)
            key=stratum(c,float(freq),float(info))
            if rs in ids:
                r=rs.decode()
                assert leads[r][:2]==(c.decode(),x) and r not in found
                assert {ea.decode(),nea.decode()}==alleles[r]
                found[r]=(key,D(pni.decode()),D(pi.decode()),float(info))
            elif x in positions[c]:
                samepos[c.decode(),x]=rs.decode()
            elif len(ea)==len(nea)==1:
                close=[y for y in positions[c] if abs(x-y)<=1000000]
                groups=[local[y,key] for y in close] if close else [bg[key]]
                for v in groups:
                    v[0]+=1
                    v[1]+=float(pni)<5e-8
                    v[2]+=float(pni)<.05/30
    print('marker peak repeated nearest_skull_bp heel_P.NI heel_P.I INFO controls below_5e-8 below_0.05/30 local local_strict local_adjusted')
    for r,(_,_,peak,ok,dist) in leads.items():
        if r not in found:
            print(r,peak,ok,dist,'absent',samepos.get(leads[r][:2],'-'))
            continue
        key,p,pi,q=found[r]
        print(r,peak,ok,dist,p,pi,q,*bg[key],*local[leads[r][1],key])
    margins=[]
    for chrom in sorted({leads[r][0] for r in found}):
        rest=[r for r in found if leads[r][0]!=chrom]
        pool=[local[leads[r][1],found[r][0]] for r in rest]
        obs=sum(found[r][1]<cut for r in rest)
        margins.append(obs-expected([(k,n) for n,k,_ in pool]))
    print('omit one chromosome: number, min and max excess over local',
          len(margins),round(min(margins),4),round(max(margins),4))
    print('subset sought found strict adjusted strict_PI adjusted_PI expected_strict expected_adjusted local_strict local_adjusted')
    for name,allids in [('all',list(leads)),('peak',[r for r,l in leads.items() if l[3]]),
                        ('other',[r for r,l in leads.items() if not l[3]]),
                        ('near',[r for r,l in leads.items() if l[4]<=1000000]),
                        ('far',[r for r,l in leads.items() if l[4]>1000000])]:
        group=[found[r] for r in allids if r in found]
        counts=[sum(row[i]<t for row in group) for i in [1,2] for t in (cut,adj)]
        controls=[bg[row[0]] for row in group]
        nearby=[local[leads[r][1],found[r][0]] for r in allids if r in found]
        print(name,len(allids),len(group),*counts,
              *(round(expected([(v[i],v[0]) for v in pool]),4) for pool in (controls,nearby) for i in [1,2]))


if __name__=='__main__':
    run(Path(sys.argv[1]))
