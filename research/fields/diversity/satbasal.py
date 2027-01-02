"""Arithmetic and precision audit of Gelabert et al. (2021), human Table S3."""
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
import sys
import openpyxl
import matplotlib.pyplot as plt
import numpy as np


def data(root):
    sheet=openpyxl.load_workbook(root/'sat4.xlsx',read_only=True,data_only=True)['Table S3']
    header,*body=sheet.values
    assert header[:8]==('Pop A','Pop B','Pop C','Pop D','f4 -value','SD','Z score','SNPs')
    rows=[]
    for i,r in enumerate(body,2):
        if not any(x is not None for x in r):
            continue
        assert (r[0],r[2],r[3])==('Dzuzuana2','SAT29','Mbuti')
        rows.append((i,r[1],*[F(str(v)) for v in r[4:7]],int(r[7])))
    assert len(rows)==len(set(r[1] for r in rows))==29
    return rows


def limits(f,s):
    eps=F(1,2000000)
    assert s>eps
    vals=[(f+a)/(s+b) for a in [-eps,eps] for b in [-eps,eps]]
    return min(vals),max(vals)


def compatible(row):
    _,_,f,s,z,_=row
    low,high=limits(f,s)
    return low<=z+F(1,200) and high>=z-F(1,200)


def main(root,chart):
    rows=data(root)
    names=[r[0] for r in openpyxl.load_workbook(root/'sat3.xlsx',read_only=True)['Table S2'].values]
    print('S2 F6 labels',[n for n in names if str(n).startswith('F6')])
    print('row comparator sites reported ratio low high plausible rounding')
    for row in rows:
        i,label,f,s,z,n=row
        print(i,label,n,float(z),*[round(float(x),6) for x in (f/s,*limits(f,s))],compatible(row))
    print('abs >=3 reported and derived',sum(abs(r[4])>=3 for r in rows),sum(abs(r[2]/r[3])>=3 for r in rows))
    print('compatible',sum(map(compatible,rows)))
    for last in [rows[-4:], [x for x in rows[-4:] if x[1]!='F6-260']]:
        zsum=sum(float(x[2]/x[3]) for x in last)
        n=len(last)
        print('illustrative standardized sum n',n)
        for rho in [0,.25,.5,.75,1]:
            print(rho,round(zsum/sqrt(n+n*(n-1)*rho),5))
    fig,(ax,bx)=plt.subplots(1,2,figsize=(10,5),layout='constrained',gridspec_kw={'width_ratios':[1,1.3]})
    for i,_,f,s,z,_ in rows:
        ax.scatter(float(f/s),float(z),c='#246963' if compatible(rows[i-2]) else '#ba4a22',s=30)
    ax.plot([-1.2,5],[-1.2,5],ls='--',color='gray')
    ax.set(title='All 29 contrasts',xlabel='Estimate divided by SD',ylabel='Reported Z score')
    bad=[x for x in rows if not compatible(x)]
    y=np.arange(len(bad))
    for j,(_,name,f,s,z,n) in enumerate(bad):
        bx.plot([float(f/s),float(z)],[j,j],color='#a0a9ad')
    bx.scatter([float(x[4]) for x in bad],y,color='#ba4a22',label='Reported Z',zorder=3)
    bx.scatter([float(x[2]/x[3]) for x in bad],y,color='#246963',label='Estimate / SD',zorder=3)
    bx.set(yticks=y,yticklabels=[x[1] for x in bad],xlabel='Standardized value',title='Five discrepancies',ylim=(-1.1,4.4))
    bx.legend(frameon=False,loc='lower right')
    fig.savefig(chart,dpi=145)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
