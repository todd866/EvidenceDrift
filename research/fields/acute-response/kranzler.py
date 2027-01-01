"""Optional local inputs as for b1joint.py, then Kranzler paper and NICE B2."""
from contextlib import redirect_stdout
from io import StringIO
from math import log,exp,sqrt
from pathlib import Path
from sys import argv
from subprocess import check_output
from hashlib import sha256
import pymupdf
with redirect_stdout(StringIO()):
    from b1joint import b,pool,doc

def pdf(i,url,digest):
    data=Path(argv[i]).read_bytes() if len(argv)>i else check_output(['curl','-fsSL',url])
    assert sha256(data).hexdigest()==digest
    return pymupdf.open(stream=data,filetype='pdf')
paper=pdf(3,'https://ucsdim.com/wp-content/uploads/2022/11/Sertraline_Treatment_of_Co_occurring_Alcohol.4.pdf',
          '073959db5c6519488778d8978968e0e2ee998d49949469b5b6c4d0e364fdb854')
less=pdf(4,'https://www.nice.org.uk/guidance/ng222/evidence/b2-forest-plots-for-treatment-of-a-new-episode-of-less-severe-depression-pdf-400716158872',
         '0f1aad7fb4cefd3193fb42efe954a47f5111d72d65f724560c0484c98a3396c3')
def text(d,j):return ' '.join(d[j-1].get_text().split())
assert 'Figure 305: Response' in text(less,87) and 'Figure 403: Response' in text(doc,124)
for token in ('54.8% vs. 67.4%','64% vs. 47%','58% vs. 77%','10.52','5.23','5.57',
              '58.7% 56.0%','55.7% 78.3%'):
    assert token in text(paper,5)
assert '328 patients provided postbaseline information' in text(paper,3)
def fits(x,n,k):return (2*k-1)*n<=2*x<(2*k+1)*n
def cells(cap,percent):
    return [(x,n) for n in range(1,cap+1) for x in range(1,n)
            if fits(100*x,n,percent)]
def pearson(x,n,y,m):
    return (n+m)*(x*m-y*n)**2/(n*m*(x+y)*(n+m-x-y))
def search(N,M,X,Y,overall,stat):
    raw=[(x,n,y,m) for x,n in cells(N,X) for y,m in cells(M,Y)
         if fits(1000*(x+y),n+m,overall)]
    hits=[r for r in raw if abs(pearson(*r)-stat)<.005]
    print('percentage fits',len(raw),'also Pearson',hits)
    return hits
A=search(89,100,64,47,548,5.23)
B=search(70,69,58,77,674,5.57)
def effect(r):
    x,n,y,m=r
    return log(x*(m-y)/(y*(n-x))),1/x+1/(n-x)+1/y+1/(m-y)
def interaction(a,b):
    l,u=effect(a)
    k,v=effect(b)
    return (l-k)**2/(u+v)
pairs=[(a,h) for a in A for h in B if abs(interaction(a,h)-10.52)<.005]
print('joint',pairs)
(a,h),=pairs
def report(r):
    z,v=effect(r)
    print(r,'OR',*(round(exp(z+i*sqrt(v)),4) for i in (0,-1.96,1.96)),
          'RD pp',round(100*(r[0]/r[1]-r[2]/r[3]),2))
recorded=[]
for j,rates,candidate in [(347,(64,47),a),(348,(58,77),h)]:
    row=b[j-1]
    orig=tuple(row[k] for k in (16,22,50,56))
    assert 'Kranzler' in row[0] and row[38]==row[72]=='NA'
    assert (orig[0],orig[2])==tuple(round(rate*row[k]/100) for rate,k in zip(rates,(39,73)))
    recorded.append(orig)
    report(orig)
    report(candidate)
print('interaction',interaction(*recorded),interaction(a,h))
# Figure 403 sertraline subgroup in plot order
rows=[(25,43,17,39),(50,99,40,101),(128,278,32,91),(19,44,15,39),
      recorded[0],(33,80,20,85),(71,129,45,129),(17,40,7,26),(77,149,49,150),(28,39,12,38)]
assert list(map(sum,zip(*rows)))==[481,990,263,798]
print('published',pool(rows)[:4])
rows[4]=a
print('substitute',pool(rows)[:4])
assert pairs==[((56,88,47,100),(40,69,53,69))]
assert round(interaction(a,h),2)==10.52
assert [round(v,2) for v in pool(rows[:4]+[recorded[0]]+rows[5:])[:4]]==[1.47,1.31,1.66,6.52]
for j,orig,r in zip([347,348],recorded,[a,h]):
    X,N,Y,M=orig
    x,n,y,m=r
    assert N==n+1 and m==M
    p,q=X/b[j-1][39],Y/b[j-1][73]
    u,v=b[j-1][39]/N,b[j-1][73]/M
    parts=(p-q)*(u+v)/2,(u-v)*(p+q)/2
    assert abs(sum(parts)-(X/N-Y/M))<1e-12
    print(j,'components in pp',*[round(100*t,3) for t in parts])
    print('range over one extra outcome in postbaseline roster')
    for extra in [0,1]:report((x+extra,N,y,M))
# Further checks not used to select tables. The paper reports 5.07 for
# the stratum comparison. Ordinary unadjusted Pearson does not match it.
print('aggregate strata Pearson',pearson(a[0]+a[2],a[1]+a[3],h[0]+h[2],h[1]+h[3]))
print('completion A',52/89,53/89)
# Equal-weight logit contrasts in the saturated 2 x 2 logistic model
from math import erfc
cells4=[(56,88),(47,100),(40,69),(53,69)]
i,j,k,l=[log(x/(n-x)) for x,n in cells4]
variance=sum(1/x+1/(n-x) for x,n in cells4)
for contrast,target,digits in [(i+j-k-l,.024,3),(i-j+k-l,.68,2),(i-j-k+l,.001,3)]:
    wald=contrast**2/variance
    p=erfc(sqrt(wald/2))
    assert round(p,digits)==target
    print('Wald',wald,p)
assert round((i+j-k-l)**2/variance,2)==5.07
