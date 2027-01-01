"""CD014722.pub2 figures 4.6-4.10. Mauritius Table 2 transcribed independently."""
from math import sqrt
from hashlib import sha256
from urllib.request import urlopen
import pymupdf
from scipy.stats import f,t

data=urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC10594594.1/PMC10594594.1.pdf',timeout=60).read()
assert sha256(data).hexdigest()=='a0032c5b053232b9bf4ae4825fc0afaf6b1eba89c8f6a92204af1084b3d81a99'
pdf=pymupdf.open(stream=data,filetype='pdf')
def plot(page,number):
    return ' '.join(pdf[page-1].get_text().split()).split('Analysis '+number+'.')[1].split('Analysis ')[0]
a=plot(470,'4.6')
b=plot(471,'4.7')
assert '47.45 SD 7.95 Total 80 80' in a and '50.49 SD 10.94 Total 80 80' in a
assert '0.59 49.74 1.14 SD 1.16 9.19 0.9 Total 50 80 68 198' in b
assert '0.55 49.98 1.14 SD 1.23 11.07 0.83 Total 40 90 57 187' in b

def calc(x,s,n,y,u,m):
    k=n+m
    g=(x-y)*(1-3/(4*k-9))/sqrt(((n-1)*s*s+(m-1)*u*u)/(k-2))
    return g,1/n+1/m+g*g/(2*(k-3.94))

for control in (90,80):
    rows=[calc(.59,1.16,50,.55,1.23,40),calc(49.74,9.19,80,49.98,11.07,control),
          calc(1.14,.90,68,1.14,.83,57)]
    v=1/sum(1/w for g,w in rows)
    mu=v*sum(g/w for g,w in rows)
    assert sum((g-mu)**2/w for g,w in rows)<2
    print('controls, weight, g, limits',control,v/rows[1][1],mu,mu-1.96*sqrt(v),mu+1.96*sqrt(v))
    if control==90:assert round(100*v/rows[1][1],1)==44.3
# Means and SDs from Rivet-Duval et al. Table 2, post and six months.
for tag,post,late in [('RADS',(47.45,7.95,50.49,10.94),(49.74,9.19,49.98,11.07)),
                      ('YCI',(102.74,13.05,98.31,14.27),(99.30,12.87,95.83,12.92)),
                      ('RSE',(18.33,3.97,21.46,5.21),(18.64,4.54,20.80,4.92))]:
    print(tag,[round(calc(x,s,80,y,u,80)[0],4) for x,s,y,u in (post,late)])
print('coping p',f.sf(6.75,1,157))
assert f.sf(6.755,1,157)>.01
for page,num,sd1,sd2 in [(471,'4.8',2.85,3.04),(472,'4.10',2.52,3.12)]:
    s=plot(page,num)
    assert f'13.78 SD {sd1} Total 95' in s and f'16.05 SD {sd2} Total 88' in s
    se=sqrt(sd1**2/95+sd2**2/88)
    for rho in (0,.05,.10):
        half=(1.96 if rho==0 else t.ppf(.975,4)*sqrt(1+(183/6-1)*rho))*se
        print(num,rho,round(-2.27-half,3),round(-2.27+half,3))
