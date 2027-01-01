"""NICE B1. Denominator stress test, not a reconstruction of trial estimands."""
from collections import Counter
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from subprocess import check_output
from sys import argv
from openpyxl import load_workbook

url = 'https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871'
data = Path(argv[1]).read_bytes() if len(argv)>1 else check_output(['curl','-fsSL',url])
assert sha256(data).hexdigest()=='906f4bab77b5a35406733a6307156d436d04381c0b78c2f8b4759fe3b41bb892'
b = list(load_workbook(BytesIO(data),read_only=True,data_only=True)['Primary endpoint outcomes'].values)
for k in (0,34):
    assert tuple(b[3][i+k] for i in (16,38,39))==('Number Resp','N_Rand','N_Compl')
def count(x):
    return type(x) in (int,float) and x>=0 and x==int(x)
def sign(x):
    return (x>0)-(x<0)
summary = Counter()
groups = {'placebo':Counter(),'other':Counter()}
for j,r in enumerate(b,1):
    if r[5]!=2 or r[7]!='Oral' or r[41]!='Oral':
        continue
    summary['oral']+=1
    if not all(count(r[i]) for i in (16,38,50,72)):
        summary['missing_response_or_N']+=1
        continue
    if not all(count(r[i]) for i in (39,73)):
        summary['missing_C']+=1
        continue
    a,n,c,d,m,e = (int(r[i]) for i in (16,38,39,50,72,73))
    if not (0<c<=n and 0<e<=m and a<=n and d<=m):
        print('invalid',j,r[0],a,n,c,d,m,e)
        summary['invalid']+=1
        continue
    g=groups['placebo' if 'Pill placebo' in (r[6],r[40]) else 'other']
    g['included']+=1
    outside=max(a-c,0)+max(d-e,0)
    if outside:
        g.update(excess=1,arms=int(a>c)+int(d>e),minimum=outside,locf=int('LOCF' in str(r[1]).upper()))
        print('excess',j,r[0],a,n,c,d,m,e,outside)
        continue
    # A deliberately naive substitution. Passing the count test is insufficient.
    x,y=a*m-d*n,a*e-d*c
    flip=sign(x)*sign(y)<0
    large=20*abs(x*c*e-y*n*m)>=n*m*c*e
    g.update(fits=1,flip=int(flip),large=int(large),tie_change=int((x==0)!=(y==0)),
             locf_fits=int('LOCF' in str(r[1]).upper()),same=int(c==n and e==m))
    if flip or large:
        print('stress',j,r[0],round(100*x/(n*m),2),round(100*y/(c*e),2),flip,large)
print(summary)
print(groups)
print(sum(groups.values(),Counter()))

# Hand transcription of NICE NG222 final B3, p.141, figure 437, 82.4.2.
import pymupdf
from math import log,exp,sqrt
link='https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873'
pdf=Path(argv[2]).read_bytes() if len(argv)>2 else check_output(['curl','-fsSL',link])
assert sha256(pdf).hexdigest()=='002dda1bdf45ad41db7e44948cc39643b5ed1f8d8fb655965db3448781b326ac'
doc=pymupdf.open(stream=pdf,filetype='pdf')
assert 'Figure 437: Response (ITT)' in ' '.join(doc[140].get_text().split())
studies=[
(14,34,4,29),(65,165,51,149),(14,15,6,12),(25,41,12,40),(8,15,5,15),
(22,45,14,45),(49,75,48,76),(21,32,14,39),(23,40,14,42),(70,110,29,47),
(30,60,29,57),(23,51,19,46),(26,64,14,67),(31,92,27,95),(26,41,23,36),
(24,38,15,42),(26,73,25,78),(37,60,21,60),(33,83,35,83),(85,186,39,169),
(152,164,157,162)]
assert list(map(sum,zip(*studies)))==[804,1484,601,1389]
assert b[636][0]=='Versiani 1989' and tuple(b[636][i] for i in (16,38,50,72))==studies[-1]
def pool(rows,mh=True):
    y=[log(a*m/(n*d)) for a,n,d,m in rows]
    v=[1/a-1/n+1/d-1/m for a,n,d,m in rows]
    w=[1/i for i in v]
    def avg(weights):
        return sum(i*j for i,j in zip(y,weights))/sum(weights)
    center=log(sum(a*m/(n+m) for a,n,d,m in rows)/sum(d*n/(n+m) for a,n,d,m in rows)) if mh else avg(w)
    q=sum(i*(j-center)**2 for i,j in zip(w,y))
    df=len(rows)-1
    tau=max(0,(q-df)/(sum(w)-sum(i*i for i in w)/sum(w)))
    weights=[1/(i+tau) for i in v]
    z=avg(weights)
    return exp(z),exp(z-1.96/sqrt(sum(weights))),exp(z+1.96/sqrt(sum(weights))),q,tau,100*max(0,1-df/q),100*w[-1]/sum(w),100*weights[-1]/sum(weights)
full=pool(studies)
assert [round(x,2) for x in full[:5]]==[1.36,1.13,1.64,140.00,.14] and round(full[5])==86
assert max(d/m for _,_,d,m in studies[:-1]) < 157/162
for mode in (True,False):
    deletions=[pool(studies[:i]+studies[i+1:],mode) for i in range(len(studies))]
    print('MH center' if mode else 'IV center','RR, CI, Q, tau squared, I squared %, final row shares (IV, RE) %',pool(studies,mode))
    print('omit Versiani',deletions[-1][:6])
    print('other omissions, Q range',min(v[3] for v in deletions[:-1]),max(v[3] for v in deletions[:-1]))
print('next highest placebo response',max(d/m for _,_,d,m in studies[:-1]))
