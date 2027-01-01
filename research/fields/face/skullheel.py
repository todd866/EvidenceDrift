"""Reconcile skull Table S1 with the original heel eBMD summary statistics."""
from decimal import Decimal as D
from hashlib import file_digest
from pathlib import Path
import gzip
import re
import sys
import pymupdf


def table(path):
    with path.open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()=='1c8fa6cf2166d9d2294307055cf82bee09b7fb603cdac35129a4c4e6d88347f9'
    rows={}
    with pymupdf.open(path) as doc:
        for i in [12,13]:
            text=' '.join(doc[i].get_text().split()).split('P_eBMD ')[1].split(' Marker Description')[0]
            for row in re.split(r'(?=\b\d+ \d{5,9} \d+[pq])',text):
                if not row:
                    continue
                chrom,pos=row.split()[:2]
                rs,tail=re.search(r'(rs\d+[*#]*) (.*)',row).groups()
                a,f,b,p,j,pj,locus,var,fn,pfn,ls,pls,h,ph=tail.split()
                key=(chrom,pos,rs.rstrip('*#'))
                assert key not in rows
                rows[key]=(a,D(f),D(b),D(j),locus,D(h),D(ph),D(p),D(fn),D(pfn),D(ls),D(pls),'#' in rs)
    assert len(rows)==78 and sum(r[-1] for r in rows.values())==2
    return rows


def align(a,ea,nea,f,b):
    if a==ea and ea!=nea:
        return f,b
    if a==nea and ea!=nea:
        return 1-f,-b
    raise ValueError('allele mismatch')


def sign(x):
    return int(x>0)-int(x<0)


def read_heel(path,rows):
    wanted={r.encode() for c,p,r in rows}
    found={}
    wanted.add(b'rs296418')
    shape_hits=0
    with gzip.open(path,'rb') as f:
        assert f.readline().decode().split()=='SNPID RSID CHR BP EA NEA EAF INFO BETA SE P P.I P.NI N'.split()
        for line in f:
            if line.split(b'\t',2)[1] not in wanted:
                continue
            _,rs,c,pos,ea,nea,freq,info,b,se,p,pi,pni,n=line.decode().split()
            key=(c,pos,rs)
            if rs=='rs296418':
                assert key==('6','133656063','rs296418') and (ea,nea)==('A','G')
                shape_hits+=1
                print('shape lead',rs,ea,b,se,pni,n)
            if key in rows and not rows[key][-1]:
                assert key not in found
                found[key]=(ea,nea,D(freq),D(b),D(pni))
    assert shape_hits==1
    return found


def run(root):
    rows=table(root/'sk2.pdf')
    for threshold in (D(2),D('.05')/78,D('5e-8')):
        selected=[t for t in rows.values() if t[6]<threshold]
        rev=[t for t in selected if t[2]*t[5]<0]
        print('table threshold n opposite null loci opposite_loci joint_opposite',threshold,len(selected),len(rev),
              sum(t[5]==0 for t in selected),len({t[4] for t in selected}),
              len({t[4] for t in rev}),sum(t[3]*t[5]<0 for t in selected))
    for site,i in [('hip',8),('spine',10),('heel',5)]:
        for threshold in (D('.05')/78,D('5e-8')):
            strong=[t for t in rows.values() if t[i+1]<threshold and t[7]<D('5e-8')]
            print('marginal both',site,threshold,len(strong),sum(t[2]*t[i]<0 for t in strong))
    with (root/'heel.gz').open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()=='bb5fa6e079a06f9129ae37f94f11f1feb90bb04f995f3c4544a4e6ac3f8fc4ac'
    found=read_heel(root/'heel.gz',rows)
    print('matched',len(found),'of',len(rows),'including two excluded proxies in denominator')
    out=[]
    print('rs A1 EA NEA skull_freq heel_aligned_freq skull joint printed_heel aligned_heel printed_p original_p strict')
    for k,(a,f,b,j,loc,h,ph,ps,fn,pfn,ls,pls,proxy) in rows.items():
        if proxy or k not in found:
            print('proxy' if proxy else 'unmatched',k[-1])
            continue
        ea,nea,freq,beta,p=found[k]
        g,x=align(a,ea,nea,freq,beta)
        pal={ea,nea} in ({'A','T'},{'C','G'})
        tight=not pal and abs(g-f)<=D('.05')
        out.append((b,j,h,x,p,tight,ps,loc))
        if k[-1] in ('rs11759873','rs13204469'):
            print('site check',k[-1],ps,fn,pfn,ls,pls)
        if sign(h)!=sign(x) or sign(x)!=sign(b) or abs(x-h)>D('.0005') or sign(j)!=sign(b):
            print(k[-1],a,ea,nea,f,g,b,j,h,x,ph,p,tight)
    both=[t for t in out if t[5] and max(t[4],t[6])<D("5e-8")]
    print("strict both n opposite",len(both),sum(t[0]*t[3]<0 for t in both))
    print('heel sign discrepancies',sum(sign(t[2])!=sign(t[3]) for t in out))
    print('subset n printed_opposite aligned_opposite joint_opposite aligned_zero loci')
    for name,pmax in [('all',D(2)),('bonf',D('.05')/78),('gws',D('5e-8'))]:
        for strict in (False,True):
            subset=[t for t in out if t[4]<pmax and (not strict or t[5])]
            print(name+('_strict' if strict else ''),len(subset),
                  *(sum(t[i]*t[j]<0 for t in subset) for i,j in [(0,2),(0,3),(1,3)]),
                  sum(t[3]==0 for t in subset),len({t[-1] for t in subset}))


if __name__=='__main__':
    run(Path(sys.argv[1]))
