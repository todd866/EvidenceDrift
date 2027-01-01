"""Read two public Cochrane PDFs with PyMuPDF and verify published aggregate rows."""
from hashlib import sha256
from math import sqrt,erfc
from urllib.request import urlopen
import pymupdf

def page(pmc,digest,number):
    stem=f'PMC{pmc}.1'
    data=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/{stem}/{stem}.pdf',timeout=60).read()
    assert sha256(data).hexdigest()==digest
    with pymupdf.open(stream=data,filetype='pdf') as pdf:
        return ' '.join(pdf[number-1].get_text().split())

early=page(8094402,'2dc03552e431281786c832becdec366d285eb74c2b9e9036ca61f66f83cee2b1',64)
late=page(10594594,'a0032c5b053232b9bf4ae4825fc0afaf6b1eba89c8f6a92204af1084b3d81a99',484).split('Analysis 6.11.')[1]
assert all(x in early for x in ['Tol 2012','11.77 10.03 SD 4.83 8.76','Total 16 199',
    '11.39 12.17 SD 5.26 7.97','Total 17 200','Std. Mean Difference','0.05 [-0.15 , 0.24]'])
assert all(x in late for x in ['Fine 2021 (1) Tol 2012 (1)','Child PTSD Symptom Scale',
    'Mean 6.12 11.77 SD 5.91 8.76 Total 23 199','Mean 6.7 11.39 SD 8.25 7.97 Total 26 200',
    '85.5% 100.0% Mean Difference','0.38 [-1.26 , 2.02]','0.24 [-1.28 , 1.76]'])
rows=[(6.12,5.91,23,6.70,8.25,26),(11.77,8.76,199,11.39,7.97,200)]
raw=[]
std=[]
for x,s,a,y,t,b in rows:
    n=a+b
    raw.append((x-y,s*s/a+t*t/b))
    g=(x-y)*(1-3/(4*n-9))/sqrt(((a-1)*s*s+(b-1)*t*t)/(n-2))
    std.append((g,n/(a*b)+g*g/(2*(n-3.94))))

def interval(m,v):
    return tuple(round(x,2) for x in (m,m-1.96*sqrt(v),m+1.96*sqrt(v)))

def pool(pairs):
    (x,v),(y,u)=pairs
    q=(x-y)**2/(v+u)
    assert q<1  # DerSimonian-Laird tau squared is zero
    w=v/(v+u)
    m=x*(1-w)+y*w
    se=sqrt(v*u/(v+u))
    print('Tol weight, Q, effect, interval, p',round(w,4),round(q,4),round(m,5),
          interval(m,se*se),round(erfc(abs(m)/se/sqrt(2)),4))
    return interval(m,se*se)

assert interval(*std[1])==(.05,-.15,.24)
assert interval(*raw[1])==(.38,-1.26,2.02)
assert pool(raw)==(.24,-1.28,1.76)
pool(std)
# Illustrative Tol-only inflation assuming 24 equally sized school clusters.
for rho in [.01,.05,.1]:
    print('assumed ICC',rho)
    pool([raw[0],(raw[1][0],raw[1][1]*(1+(399/24-1)*rho))])
