"""BMC Psychiatry 2023, doi:10.1186/s12888-023-05382-8. Optional PMC cache directory."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import sys

base="https://pmc-oa-opendata.s3.amazonaws.com/PMC10675869.1/"
for name,pin in [
    ("12888_2023_5382_Fig2_HTML.jpg","a266154d45500ece1a8061a1fe7329bd10b9eba0d4b35154ce943b23848f1f40"),
    ("12888_2023_5382_Fig4_HTML.jpg","97ccf08c3b1221f9ee5a20f19260dd98d1ddc11bba8f9436f0a3400f720e5fe0"),
    ("PMC10675869.1.xml","1f828125891c9ce6d851e83bc3a95eccc548471aa129113e702dba30b9ed1d44")]:
    raw=(Path(sys.argv[1])/name.removesuffix(".xml")).read_bytes() if sys.argv[1:] else urlopen(base+name,timeout=45).read()
    assert sha256(raw).hexdigest()==pin
abstract="".join(ET.fromstring(raw).find(".//abstract").itertext())
assert "RR 0.67, 95% CI 0.50—0.87" in abstract and "RR 0.53, 95% CI 0.30—0.93" in abstract

# Manual transcription, escitalopram failures, total, comparator failures, total.
# rows = Figure 4 citalopram, response = Figure 2 citalopram.
from math import sqrt,log,exp,erfc
rows=[
("Burke",175,252,93,127),("Colonna",84,175,104,182),("Lepola",78,156,98,161),
("Moore",65,142,90,152),("Ou",45,115,51,117),("SCT",90,129,89,128),
("Yevtushenko",12,109,55,110),]
response=[("Burke",130,252,70,127),("Colonna",71,175,86,182),("Lepola",61,156,82,161),
("Moore",37,142,65,152),("Ou",32,115,30,117),("SCT",74,129,74,128),
("Yevtushenko",6,109,20,110)]
def pool(data,odds=False):
    y=[log(a*(m-b)/(b*(n-a)) if odds else (a/n)/(b/m)) for _,a,n,b,m in data]
    w=[1/(1/a+1/(n-a)+1/b+1/(m-b) if odds else 1/a-1/n+1/b-1/m) for _,a,n,b,m in data]
    mh=log(sum(a*(m-b if odds else m)/(n+m) for _,a,n,b,m in data)/sum(b*(n-a if odds else n)/(n+m) for _,a,n,b,m in data))
    q=sum(j*(i-mh)**2 for i,j in zip(y,w))
    df=len(data)-1
    tau=max(0,(q-df)/(sum(w)-sum(v*v for v in w)/sum(w)))
    weights=[1/(1/v+tau) for v in w]
    mu=sum(v*i for v,i in zip(weights,y))/sum(weights)
    se=1/sqrt(sum(weights))
    return tuple(x for x in (exp(mu),exp(mu-1.96*se),exp(mu+1.96*se),erfc(abs(mu)/se/sqrt(2)),q,100*max(0,1-df/q),tau))

ssri=rows+[("Kasper",106,174,114,164),("Kennedy",54,102,55,103),("Mao",59,123,55,117),
           ("Baldwin",73,166,62,159),("Boulenger",89,232,113,227),
           ("Alexopoulos",88,136,82,138),("Ventura",47,107,46,108)]
def fixed(data):
    R=sum(a*m/(n+m) for _,a,n,b,m in data)
    S=sum(b*n/(n+m) for _,a,n,b,m in data)
    se=sqrt(sum((n*m*(a+b)-a*b*(n+m))/(n+m)**2 for _,a,n,b,m in data)/(R*S))
    return tuple(R/S*exp(z*se) for z in (0,-1.96,1.96))

all_resp=response+[("Kasper",95,174,103,164),("Kennedy",36,102,40,103),("Mao",29,123,28,117),
                   ("Baldwin",54,166,48,159),("Boulenger",70,232,83,227),
                   ("Alexopoulos",68,136,62,138),("Ventura",29,107,33,108)]

def short(v,k=3):
    return tuple(round(x,k) for x in v)
def check(data,method,target,events):
    assert tuple(sum(r[i] for r in data) for i in range(1,5))==events
    assert short(method(data)[:3],2)==target

check(response,fixed,(.84,.75,.93),(411,1078,427,977))
check(all_resp,fixed,(.88,.82,.95),(792,2118,824,1993))
check(rows,pool,(.80,.66,.96),(549,1078,580,977))
check(ssri,pool,(.89,.81,.99),(1065,2118,1107,1993))
assert short([pool(x)[4] for x in [response,all_resp,rows,ssri]],2)==(14.44,19.55,31.74,41.47)
assert [(r[0],r[2],r[4]) for r in ssri]==[(r[0],r[2],r[4]) for r in all_resp]
for data,fn in [(all_resp,fixed),(ssri,pool)]:
    for title,part in [('all',data),('citalopram',data[:7]),('others',data[7:]),
                       ('all minus Y',data[:6]+data[7:]),('citalopram minus Y',data[:6])]:
        print(fn.__name__,title,short(fn(part)), "I2",round(pool(part)[5],2))
    # Independent subgroup log-RR contrast with separate SEs inferred from symmetric log CIs.
    a,b=[fn(part) for part in (data[:7],data[7:])]
    se=sqrt(sum((log(x[2]/x[1])/3.92)**2 for x in [a,b]))
    print("contrast P",erfc(abs(log(a[0]/b[0]))/se/sqrt(2)))
    print("alternative random odds",short(pool(data[:7],True)[:3]))
    for part in [data[:7],data]:
        print("omissions with CI containing one", [r[0] for i,r in enumerate(part)
              if fn(part[:i]+part[i+1:])[1]<=1<=fn(part[:i]+part[i+1:])[2]])
print("NICE count sensitivity",short(pool(rows[:6]+[("Y NICE",20,109,79,110)])))
