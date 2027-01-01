"""Read small ranges of public Phase 3 data in memory. Emit only aggregate LD."""
from concurrent.futures import ThreadPoolExecutor
import gzip,struct,subprocess
from hashlib import sha256
from pathlib import Path
from statistics import median
import sys
from vaultld import pairs,panels,extract,get,pins
from pyliftover import LiftOver

BASE='https://1000genomes.s3.amazonaws.com/release/20130502/'

def fetch(name,offset=None):
    cmd=['curl','-fsSL','--max-time','90','--retry','3','--max-filesize','3000000']
    if offset is not None:
        cmd+=['-r',f'{offset}-{offset+524287}']
    return subprocess.check_output(cmd+[BASE+name])

def index(data,chrom):
    b=gzip.decompress(data)
    assert b[:4]==b'TBI\x01'
    nr,fmt,*_,size=struct.unpack_from('<8i',b,4)
    assert (nr,fmt)==(1,2) and b[36:36+size]==chrom.encode()+b'\0'
    off=36+size
    n,=struct.unpack_from('<i',b,off)
    off+=4
    for _ in range(n):
        _,k=struct.unpack_from('<Ii',b,off)
        off+=8+16*k
    n,=struct.unpack_from('<i',b,off)
    return struct.unpack_from(f'<{n}Q',b,off+4)

def lines(blocks,skip=0):
    buf=b''
    while len(blocks)>18:
        n=int.from_bytes(blocks[16:18],'little')+1
        assert n>18
        if n>len(blocks):
            break
        data=gzip.decompress(blocks[:n])
        blocks=blocks[n:]
        buf+=data[skip:]
        skip=0
        *rows,buf=buf.split(b'\n')
        yield from rows

def chromosome(c,positions,labels,alleles=None):
    fn=f'ALL.chr{c}.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz'
    idx=index(fetch(fn+'.tbi'),c)
    header=next(row for row in lines(fetch(fn,0)) if row.startswith(b'#CHROM'))
    ids=header.split(b'\t')[9:]
    assert len(set(ids))==len(ids)==len(labels)==2504
    order={p:[i for i,k in enumerate(ids) if labels[k]==p] for p in panels}
    result={}
    for pos,rs in positions:
        addr=idx[(pos-1)//16384]
        crossed=False
        for line in lines(fetch(fn,addr>>16),addr%65536):
            cols=line.split(b'\t')
            if int(cols[1])>pos:
                crossed=True
                break
            if int(cols[1])!=pos or rs.encode() not in cols[2].split(b';'):
                continue
            assert cols[0].decode()==c and cols[8]==b'GT'
            if alleles is not None:
                alleles[rs]=(cols[3].decode(),cols[4].decode())
            calls=cols[9:]
            assert len(calls)==2504 and set(calls)<={b'0|0',b'1|0',b'0|1',b'1|1'}
            result[rs]={p:b''.join(calls[i][::2] for i in ii) for p,ii in order.items()}
            break
        if rs not in result:
            assert crossed
            print('not found',c,pos,rs)
    return result

def ld(a,b):
    n=len(a)
    assert n==len(b)
    x,y=a.count(b'1'),b.count(b'1')
    xy=sum(u==v==49 for u,v in zip(a,b))
    den=x*y*(n-x)*(n-y)
    return (n*xy-x*y)**2/den if den else None

def run(root):
    for k,h in dict(pins,**{'reverse.gz':'14a712e8e147d9fc8e9d87d51977b46f6f8ddb93efbe5d0843d86b6205f587b1'}).items():
        assert sha256((root/k).read_bytes()).hexdigest()==h
    labels={k:p.decode() for k,p,*_ in [s.split() for s in fetch('integrated_call_samples_v3.20130502.ALL.panel').splitlines()[1:]]}
    assert set(labels.values())==panels
    d,s=extract(root)
    rows=sorted(pairs(d,s),key=lambda p:p[2])
    ids={r for a,b,n in rows for r in (a,b)}|{'rs3012465'}
    inv=LiftOver(str(root/'reverse.gz'))
    grouped={}
    for c,x,r,*_ in d+s+[('6',133029797,'rs3012465')]:
        if r in ids:
            (chrom,y,_,_),=inv.convert_coordinate('chr'+c,x-1)
            assert chrom=='chr'+c
            grouped.setdefault(c,[]).append((y+1,r))
    with ThreadPoolExecutor(max_workers=3) as pool:
        parts=pool.map(lambda c:chromosome(c,grouped[c],labels),grouped)
        calls={k:v for part in parts for k,v in part.items()}
    print('markers requested and found',len(ids),len(calls))
    rows.extend((a,'rs3012465',None) for a in ('rs296418','rs11759873'))
    print('pair count min median max >=.8 >=.9 matched_Ensembl max_abs_delta')
    for a,b,n in rows:
        if a not in calls or b not in calls:
            continue
        vs={p:ld(calls[a][p],calls[b][p]) for p in sorted(panels)}
        v=[x for x in vs.values() if x is not None]
        ref=get(root,a,b)
        delta=[abs(vs[p]-x) for p,x in ref.items() if vs[p] is not None]
        print(a,b,len(v),*(round(x,6) for x in [min(v),median(v),max(v)]),
              sum(x>=.8 for x in v),sum(x>=.9 for x in v),len(delta),round(max(delta),6) if delta else '-')
if __name__=='__main__':
    run(Path(sys.argv[1]))
