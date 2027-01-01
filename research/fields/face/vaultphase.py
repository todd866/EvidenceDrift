"""Align published alleles to phased calls and measure independent dosage variation."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import re
import sys
import pymupdf
from pyliftover import LiftOver
from phasecheck import chromosome, fetch, panels, pairs, extract, pins


def bits(calls, alleles, target):
    assert set(alleles) <= set('ACGT') and len(set(alleles)) == 2 and target in alleles
    return [int(b-48 == alleles.index(target)) for b in calls]


def dose(x):
    assert len(x)%2 == 0
    return [a+b for a,b in zip(x[::2],x[1::2])]


def moments(x,y):
    # Exact within-panel sums of squares and products.
    n=len(x)
    assert n==len(y) and n
    def centered(a,b):
        return sum(i*j for i,j in zip(a,b))-Fraction(sum(a)*sum(b),n)
    return centered(x,x),centered(y,y),centered(x,y)


def report(a,b,calls,alleles,shape,density):
    u,v=shape[a]
    assert set((u,v))==set(alleles[a])
    ea,beta=density[b]
    assert ea in alleles[b] and beta
    inc=ea if beta>0 else next(t for t in alleles[b] if t!=ea)
    tab=[0]*4
    diff=0
    rows=[]
    for p in sorted(panels):
        x=bits(calls[a][p],alleles[a],u)
        y=bits(calls[b][p],alleles[b],inc)
        for i,j in zip(x,y,strict=True):
            tab[2*i+j]+=1
        dx,dy=dose(x),dose(y)
        diff+=sum(i!=j for i,j in zip(dx,dy))
        rows.append(moments(dx,dy))
    xx,yy,xy=map(sum,zip(*rows))
    assert sum(tab)==5008 and xx*yy
    left=1-xy*xy/(xx*yy)
    omitted=[1-(xy-z)**2/((xx-i)*(yy-j)) for i,j,z in rows]
    print(a,u,v,b,ea,beta,inc,*tab,diff,
          sum(z>0 for _,_,z in rows),sum(z<0 for _,_,z in rows),
          sum(i*j==0 for i,j,_ in rows),
          sum(i*j==z*z!=0 for i,j,z in rows),*(f'{float(t):.6f}' for t in (left,min(omitted),max(omitted))))


def run(root):
    for k,h in dict(pins,**{'reverse.gz':'14a712e8e147d9fc8e9d87d51977b46f6f8ddb93efbe5d0843d86b6205f587b1',
        'data.pdf':'00a74cc3df2d5f2a310a6957eb198cc43506c88733b4597c5051cc726c4b0453'}).items():
        assert sha256((root/k).read_bytes()).hexdigest()==h
    with pymupdf.open(root/'vault.pdf') as doc:
        shape={r:(u,v) for r,u,v in re.findall(r'(rs\d+) \d+ \d+ ([ACGT]) ([ACGT]) ',' '.join(doc[8].get_text().split()))}
    with pymupdf.open(root/'sk2.pdf') as doc:
        text=' '.join(' '.join(doc[i].get_text().split()) for i in [12,13])
        density={r:(u,float(beta)) for r,u,beta in re.findall(r'(rs\d+)[*#]* ([ACGT]) \S+ (\S+) ',text)}
    d,s=extract(root)
    rows=sorted((n,a,b) for a,b,n in pairs(d,s) if n<=50000)
    assert len(rows)==4
    ids={r for n,a,b in rows for r in (a,b)}
    labels={k:p.decode() for k,p,*_ in [s.split() for s in fetch('integrated_call_samples_v3.20130502.ALL.panel').splitlines()[1:]]}
    assert set(labels.values())==panels
    inv=LiftOver(str(root/'reverse.gz'))
    grouped={}
    for c,x,r,*_ in d+s:
        if r in ids:
            (chrom,y,strand,_),=inv.convert_coordinate('chr'+c,x-1)
            assert chrom=='chr'+c and strand=='+'
            grouped.setdefault(c,[]).append((y+1,r))
    calls,alleles={},{}
    for c,positions in grouped.items():
        calls.update(chromosome(c,positions,labels,alleles))
    print('shape A1 A2 density EA beta increasing n00 n01 n10 n11 dosage_diff positive negative invariant collinear residual_fraction omit_min omit_max')
    for n,a,b in rows:
        report(a,b,calls,alleles,shape,density)


if __name__=='__main__':
    run(Path(sys.argv[1]))
