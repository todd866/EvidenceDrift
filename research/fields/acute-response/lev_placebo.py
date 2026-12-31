"""Review Figures 4 and 5, PMC5087770. Arms are drug n, response, remission,
then control n, response, remission. Order by dose within each study."""
from math import exp, log, sqrt, erfc
rows=[
 ('Asnis',176,64,38,175,51,34),
 ('Asnis',177,66,37,175,51,34),
 ('Asnis',176,73,36,175,51,34),
 ('Bakish',185,91,56,185,63,33),
 ('Bakish',187,88,60,185,63,33),
 ('Gommoll',174,67,44,181,63,43),
 ('Montgomery',276,163,128,277,117,72),
 ('Sambunaris',215,90,37,214,63,39)]
def collapse(rows):
    result={}
    for name,n,r,m,*p in rows:
        totals=result.setdefault(name,[0,0,0]+p)
        assert totals[3:]==p
        for j,x in enumerate([n,r,m]):totals[j]+=x
    return [(k,*v) for k,v in result.items()]
def meta(rows,j):
    samples=[(x[j],x[1],x[j+3],x[4]) for x in rows]
    y=[log((a/n)/(b/m)) for a,n,b,m in samples]
    v=[1/a-1/n+1/b-1/m for a,n,b,m in samples]
    w=[1/u for u in v]
    mh=log(sum(a*m/(n+m) for a,n,b,m in samples)/sum(b*n/(n+m) for a,n,b,m in samples))
    q=sum(u*(t-mh)**2 for u,t in zip(w,y))
    df=len(rows)-1
    tau=max(0,(q-df)/(sum(w)-sum(u*u for u in w)/sum(w)))
    w=[1/(u+tau) for u in v]
    est=sum(u*t for u,t in zip(w,y))/sum(w)
    se=1/sqrt(sum(w))
    mhse=sqrt(sum(((a+b)*n*m/(n+m)**2-a*b/(n+m)) for a,n,b,m in samples)/
              (sum(a*m/(n+m) for a,n,b,m in samples)*sum(b*n/(n+m) for a,n,b,m in samples)))
    def ci(t,e):
        return tuple(round(exp(t+x*e),4) for x in (0,-1,1))
    print(j,[sum(x) for x in zip(*samples)],'I2',round(100*max(0,1-df/q),2),
          'MH',ci(mh,1.96*mhse),'DL',ci(est,1.96*se),'p',round(erfc(abs(est/se)/sqrt(2)),5))
    if j==3 and df==4:
        scale=sum(u*(t-est)**2 for u,t in zip(w,y))/df
        print('Hartung-Knapp t4',ci(est,2.776445*se*sqrt(scale)))
    return est,se

# Table 44 of TGA clinical assessment, p 61. Keep shared control identical.
tga=rows.copy()
tga[3:5]=[('Bakish',185,90,55,185,62,34),('Bakish',187,87,59,185,62,34)]
for label,group in [('printed',rows),('TGA',tga)]:
    for combine in (False,True):
        print(label,'combined' if combine else 'repeated')
        sample=collapse(group) if combine else group
        meta(sample,2)
        est,se=meta(sample,3)
        assert (est>1.96*se)==(not combine)
        if label=='printed' and not combine:
            assert [round(exp(est+i*1.96*se),2) for i in (0,-1,1)]==[1.30,1.06,1.59]
counts=[sum(x) for x in zip(*(x[1:] for x in collapse(tga)))]
assert counts==[1566,700,434,1032,356,222]
assert [round(100*counts[i]/counts[(i//3)*3],1) for i in (1,2,4,5)]==[44.7,27.7,34.5,21.5]


# Diagnostic only. Fractional controls preserve all dose comparisons but
# splitting does not restore independent study-level heterogeneity estimates.
from collections import Counter
k=Counter(x[0] for x in rows)
split=[(*x[:4],*(a/k[x[0]] for a in x[4:])) for x in rows]
print('fractionally split controls')
meta(split,3)
