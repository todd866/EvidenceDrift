"""NICE B1 arithmetic screen and selected forest replays. Inputs B1, paper, B2, B3."""
from collections import Counter
from hashlib import sha256
from io import BytesIO
from math import sqrt
from pathlib import Path
from subprocess import check_output
from sys import argv
import pymupdf
from scipy.stats import t
from openpyxl import load_workbook

def get(i,url,digest):
    raw=Path(argv[i]).read_bytes() if len(argv)>i else check_output(['curl','-fsSL',url])
    assert sha256(raw).hexdigest()==digest
    return raw
root='https://www.nice.org.uk/guidance/ng222/evidence/'
buf=get(1,root+'b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871',
        '906f4bab77b5a35406733a6307156d436d04381c0b78c2f8b4759fe3b41bb892')
b=list(load_workbook(BytesIO(buf),read_only=True,data_only=True)['Primary endpoint outcomes'].values)
def pdf(*args):
    return pymupdf.open(stream=get(*args),filetype='pdf')
paper=pdf(2,'https://www.ijwhr.net/pdf/pdf_IJWHR_184.pdf','7931034300606a67bc14baaaea6373304342936543464dd07e6e918c572df9c1')
less=pdf(3,'https://www.nice.org.uk/guidance/ng222/evidence/b2-forest-plots-for-treatment-of-a-new-episode-of-less-severe-depression-pdf-400716158872','0f1aad7fb4cefd3193fb42efe954a47f5111d72d65f724560c0484c98a3396c3')
more=pdf(4,'https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873','002dda1bdf45ad41db7e44948cc39643b5ed1f8d8fb655965db3448781b326ac')
def text(d,j):return ' '.join(d[j-1].get_text().split())
assert '59.8 ± 5.72' in text(paper,2)
assert '1.92 ± 1.6 2.13 ± 1.6 4.53 ± 3.24 1.56 ± 0.8' in text(paper,3)
for doc,j,k in [(less,15,36),(more,137,428),(more,190,545),(more,195,564)]:
    assert f'Figure {k}:' in text(doc,j)

def num(*v):return all(type(i) in (int,float) for i in v)
z=Counter()
for j,r in enumerate(b,1):
    if type(r[5])!=int:continue
    for k in range(6,6+34*r[5],34):
        x=r[k:k+34]
        z['arms']+=1
        for i in [14,17]:
            B,S,N,E,D,M,C,F,L=(*x[i:i+3],*x[i+6:i+9],*x[i+12:i+15])
            if num(B,S,N,E,D,M,C,F,L) and N==M==L and N>1:
                z['triples']+=1
                for label,error in [('mean',abs(E-B-C)),('sd',2*max(S,D,F)-S-D-F)]:
                    if label=="sd" and error>.15:print(j,r[0],x[0],S,D,F)
                    if error>0.15+1e-9:z[label+'_tight']+=1
                    if error>1.5+1e-9:
                        z[label+'_wide']+=1
                        print(label,j,r[0],x[0],error)
            # Necessary one-sided variance bounds with half-point slack.
            u,h=x[6:8]
            if num(E,D,M,u,h) and x[4:6]==x[12:14] and 0<u<M:
                z['remission']+=1
                if max(E-h-.5,0)**2*u/(M-u)+max(h-E-.5,0)**2*(M-u)/u>(D+.5)**2:
                    z['remission_flag']+=1
            u,h=x[10:12]
            if num(B,S,N,C,F,L,u,h) and x[8:10]==x[12:14] and N==L and 0<u<N and h==50:
                z['response']+=1
                if max(C+B/2-.75,0)**2*u/(N-u)+max(-C-B/2-.75,0)**2*(N-u)/u>(F+S/2+.75)**2:
                    z['response_flag']+=1
print(z)

def g(n,x,s,m,y,v):
    df=n+m-2
    a=(1-3/(4*df-1))*(x-y)/sqrt(((n-1)*s*s+(m-1)*v*v)/df)
    return a,1/n+1/m+a*a/(2*(n+m-3.94))
def pool(*rows):
    w=[1/v for _,v in rows]
    mu=sum(i*a for i,(a,_) in zip(w,rows))/sum(w)
    q=sum(i*(a-mu)**2 for i,(a,_) in zip(w,rows))
    tau=max(0,(q-len(w)+1)/(sum(w)-sum(i*i for i in w)/sum(w))) if len(w)>1 else 0
    w=[1/(v+tau) for _,v in rows]
    mu=sum(i*a for i,(a,_) in zip(w,rows))/sum(w)
    h=1.96/sqrt(sum(w))
    return [round(v,4) for v in (mu,mu-h,mu+h,q)]
def changes(j,i):
    r=b[j-1]
    return [(r[k+i],r[k+i+1]) for k in range(6,6+r[5]*34,34)]
assert changes(336,26)==[(-1.92,6.2),(-2.13,6.2),(-4.53,12.55),(-1.56,3.1)]
assert changes(329,29)==[(-10.17,5.67),(-2.25,7.63)]
assert all(round(v*sqrt(15),2)==s for v,(_,s) in zip([1.6,1.6,3.24,.8],changes(336,26)))
alt=[(-1.6,1.92),(-1.6,2.13),(-4.53,3.24),(.8,1.56)]
print('paired p', [float(2*t.sf(abs(x)*sqrt(15)/s,14)) for x,s in alt])
se=sqrt(sum(s*s for _,s in alt)/4*2/15)
print('Bonferroni', [min(1,float(12*t.sf(abs(x-y)/se,56))) for i,(x,_) in enumerate(alt) for y,_ in alt[i+1:]])
reported=changes(336,26)
for rows in [reported,[(x,t) for (x,_),(_,t) in zip(reported,alt)],[(x,t) for (_,t),(x,_) in zip(reported,alt)],alt]:
    def contrast(i,j):return g(15,*rows[i],15,*rows[j])
    print('428',pool(contrast(2,1)),'564',pool(contrast(2,3)))
    print('545',pool(g(10,-8.4,4.56563249,10,-1,3.39926463),contrast(1,3)))
for x in [-2.25,2.25]:
    print('36',pool(g(31,-12.1,3.80715117,43,-4.12,6.11501431),g(12,-10.17,5.67,12,x,7.63)))
for got,expected in [
    (pool(g(15,*reported[2],15,*reported[1])),[-.24,-.95,.48]),
    (pool(g(15,*reported[2],15,*reported[3])),[-.32,-1.04,.40]),
    (pool(g(10,-8.4,4.56563249,10,-1,3.39926463),g(15,*reported[1],15,*reported[3])),[-.89,-2.50,.72]),
    (pool(g(31,-12.1,3.80715117,43,-4.12,6.11501431),g(12,-10.17,5.67,12,-2.25,7.63)),[-1.40,-1.85,-.95])]:
    assert [round(v,2) for v in got[:3]]==expected
