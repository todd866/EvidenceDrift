"""Audit the denominators and precision of the published Soqotra mixture models."""
from hashlib import sha256
from pathlib import Path
import re
import sys
import numpy as np
import openpyxl
import pymupdf


def read(root):
    path=root/'sq.xlsx'
    assert sha256(path.read_bytes()).hexdigest()=='c76d4914e48350ff84537acacb6c6e23949c6c024a1aa2cba03a75c1de478ce1'
    book=openpyxl.load_workbook(path,data_only=True,read_only=True)
    def rows(i):
        result={}
        for r in book.worksheets[i-1].values:
            if r[0]!='Yemen_Soqotri':
                continue
            assert r[1].strip()=='Yemeni_Desert'
            if i==17:
                assert r[2]=='Iranian'
            key=r[i-14].strip()
            assert key not in result
            result[key]=np.array(r[i-13:7 if i==16 else 11],float)
        return result
    two,three=rows(16),rows(17)
    book.close()
    assert len(two)==708 and len(three)==707
    assert set(two)-{'Iranian'}==set(three)
    path=root/'sq.pdf'
    assert sha256(path.read_bytes()).hexdigest()=='f06e98e82213ac1fb40a830fd1a5c583601a277e0d595df2c6fad3507ed6df94'
    with pymupdf.open(path) as pdf:
        def extract(pages,third):
            text=' '.join(pdf[i-1].get_text() for i in pages)
            prefix=r'Yemen_Soqotri\s+Yemeni_Desert\s+'+(r'Iranian\s+' if third else '')
            matches=re.findall(prefix+r'(\w+)'+r'\s+([0-9.]+)'*(7 if third else 4),text)
            result={}
            for key,*v in matches:
                a=np.array(v,float)
                if key in result:
                    np.testing.assert_array_equal(result[key],a)
                result[key]=a
            return result
        s3=extract([15,16],False)
        s4=extract([19],True)
    assert len(s3)==6 and len(s4)==5
    return two,three,s3,s4


def ratio(row,z=1.96):
    # For D=B+C=1-A, Var(B)=Var(D-C) identifies Cov(D,C).
    a,b,c,sa,sb,sc,_=row
    d=b+c
    cov=(sa**2+sc**2-sb**2)/2
    assert abs(cov)<=sa*sc and d>z*sa
    u=d*d-z*z*sa*sa
    v=d*c-z*z*cov
    w=c*c-z*z*sc*sc
    delta=np.sqrt(v*v-u*w)
    return np.array([c/d,(v-delta)/u,(v+delta)/u])


def transmission(visits,q,steps):
    # Per visit, one chance q of uptake. Transmission across periods is perfect.
    return -np.expm1(visits*steps*np.log1p(-q))


def simulate(visits,loss,rng,n=50000,copies=1000,steps=20):
    # At most one successful immigrant copy per visit. If it arrives,
    # replace one random copy, then sample the next generation with drift.
    chance=copies*(-np.expm1(np.log1p(-.01)/(steps*visits)))
    assert 0<=chance<=1
    count=np.zeros(n,dtype=int)
    skill=np.zeros(n,dtype=bool)
    for _ in range(steps):
        skill &= rng.random(n)>=loss
        skill |= rng.random(n)<transmission(visits,.002,1)
        arrivals=rng.binomial(visits,chance,n)
        for i in range(arrivals.max()):
            count+=(arrivals>i)&(rng.random(n)>=count/copies)
        count=rng.binomial(copies,count/copies)
    return count.mean()/copies,np.mean(count==0),skill.mean()


def main(root,out):
    two,three,s3,s4=read(root)
    assert set(s3)=={k for k,r in two.items() if r[-1]>.05 and min(r[:2])>0}
    print('S3 vs Data 16 mismatches (PDF then workbook)')
    for k,r in s3.items():
        if not np.array_equal(two[k],r):
            print(k,r,two[k])
    print('cutoff | two positive | three positive | third >1.96 SE | possible after rounding | max z | max rounded z')
    for t in [.01,.05,.1]:
        a=np.array([v for v in three.values() if min(v[:3])>0 and v[-1]>t])
        z=a[:,2]/a[:,5]
        hi=(a[:,2]+.0005)/(a[:,5]-.0005)
        print(t,sum(v[-1]>t and min(v[:2])>0 for v in two.values()),len(a),
              sum(z>1.96),sum(hi>1.96),round(max(z),4),round(max(hi),4))
    print('S4 total %, +/-1SE endpoints, +/-1.96SE endpoints, % of B+C and Fieller endpoints')
    for k,r in s4.items():
        np.testing.assert_array_equal(three[k],r)
        est=r[2]+np.array([0,-1,1,-1.96,1.96])*r[5]
        print(k,*np.round(100*np.r_[est,ratio(r)],4))
    print('unchanged expected ancestry, varying visits: visits/period, contribution per visit, share after 20 periods, uptake probability')
    for visits in [1,10,100]:
        f=-np.expm1(np.log1p(-.01)/(20*visits))
        print(visits,round(f,9),round(transmission(visits,f,20),6),round(transmission(visits,.002,20),6))
    rng=np.random.default_rng(5153)
    print('visits, skill loss, mean marker share, marker absent, skill present')
    for visits in [1,10,100]:
        for loss in [0,.10]:
            print(visits,loss,*np.round(simulate(visits,loss,rng),6))
    plot(s4,out)


def plot(s4,out):
    import matplotlib.pyplot as plt
    fig,axes=plt.subplots(1,2,figsize=(10,3.8),layout='constrained')
    for j,(k,r) in enumerate(s4.items()):
        for ax,(x,lo,hi) in zip(axes,[r[2]+np.array([0,-1.96,1.96])*r[5],ratio(r)]):
            ax.plot([100*lo,100*hi],[j,j],lw=2,color='#17756c')
            ax.scatter(100*x,j,color='#174359',zorder=4)
    for ax,title in zip(axes,['Share of total ancestry','Share of the two smaller components']):
        ax.axvline(0,color='#899394',ls=':')
        ax.set(yticks=range(len(s4)),yticklabels=list(s4),title=title,xlabel='Percent')
        ax.invert_yaxis()
        ax.spines[['top','right','left']].set_visible(False)
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
