"""Cochrane CD006237.pub4 Analysis 1.1, inverse variance random effects."""
from math import sqrt

# Mean, SD, n intervention then comparator. Review scale, lower better.
data={
"Hees13":(1.7625,1.4875,78,2.125,1.6,39),
"Schene06":(66.19,40.36,30,83.28,41.79,32),
"Finnes17":(25.48,34.8,27,19.54,29.65,31),
"Lerner12":(1,1.2,47,2.2,2.6,25),
"Lerner15":(.8,1.4,190,1.4,2.7,190),
"Lerner20":(-.575,1.775,111,.175,1.625,97),
"Vlasveld13":(198,120,65,215,118,61),
"Volker15":(151.9,87.14,89,175.1,97.6,55),
"Geraedts14":(7.3,25.6,60,6.9,23.3,65)}
def g(a,s,n,b,t,m):
    df=n+m-2
    pooled=sqrt(((n-1)*s*s+(m-1)*t*t)/df)
    d=(a-b)/pooled*(1-3/(4*df-1))
    return d,1/n+1/m+d*d/(2*(n+m-3.94))

def pool(rows):
    vals=[g(*x) for x in rows]
    sw=sum(1/v for _,v in vals)
    avg=sum(d/v for d,v in vals)/sw
    q=sum((d-avg)**2/v for d,v in vals)
    tau=max(0,(q-len(vals)+1)/(sw-sum(1/v**2 for _,v in vals)/sw))
    w=[1/(v+tau) for _,v in vals]
    mu=sum(d*k for (d,_),k in zip(vals,w))/sum(w)
    radius=1.96/sqrt(sum(w))
    return (mu,mu-radius,mu+radius),q,[100*k/sum(w) for k in w]

est,q,w=pool(data.values())
print(est,q,w)
assert [round(x,2) for x in est]==[-.25,-.38,-.12]
assert round(q,2)==10.07 and round(w[5],1)==15.8
# JAMA Tables 3,4. Eight-hour equivalents relative to 38 hours.
def hours(a,n,b,m):
    return ((38-a)/8,14.2/8,n,(38-b)/8,13/8,m)
assert all(abs(x-y)<1e-9 for x,y in zip(hours(42.6,111,36.6,97),data["Lerner20"]))
others=[v for k,v in data.items() if k!="Lerner20"]
for label,row in [
    ("published",data["Lerner20"]),
    ("T1 hours",hours(42.6,115,36.6,96)),
    ("T2 hours",hours(41.1,111,39.9,97)),
    ("T1 absence %",(13.7,20,115,17.9,21.1,96)),
    ("T2 absence %",(12.6,20,111,19.4,21.1,97)),
    ("omit",None)]:
    result=pool(others+([row] if row else []))[0]
    print(label,round(g(*row)[0],3) if row else '-',*[round(x,4) for x in result])

assert round(100*(1-pool(others+[hours(41.1,111,39.9,97)])[0][0]/est[0]),1)==21.5
assert all(round(x,1)==y for x,y in zip(w,[9.4,5.9,5.6,6,23.6,15.8,11,11.7,10.9]))
