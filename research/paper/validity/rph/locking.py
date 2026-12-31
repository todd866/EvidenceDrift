"""Figure 7 of PMID 32420389. Order is unlocked events, total, locked events, total."""
from math import log,exp,sqrt,erfc

rows=[(22,136,58,130),(9,73,20,139),(10,75,15,68),(30,35,29,35)]


def odds(rows):
    """MH centre for Q and moment estimate for random-effects log odds ratios."""
    if len(rows)<2 or any(not (0<a<n and 0<b<m) for a,n,b,m in rows):
        raise ValueError("requires two or more studies with all positive cells")
    data=[]
    for a,n,b,m in rows:
        c,d=n-a,m-b
        data.append((log(a*d/(b*c)),1/a+1/b+1/c+1/d,a*d/(n+m),b*c/(n+m)))
    center=log(sum(x for _,_,x,_ in data)/sum(y for _,_,_,y in data))
    q=sum((d-center)**2/v for d,v,*_ in data)
    w=sum(1/v for d,v,*_ in data)
    tau=max(0,(q-len(rows)+1)/(w-sum(1/v**2 for d,v,*_ in data)/w))
    ws=sum(1/(v+tau) for d,v,*_ in data)
    mu=sum(d/(v+tau) for d,v,*_ in data)/ws
    return (exp(mu),exp(mu-1.96/sqrt(ws)),exp(mu+1.96/sqrt(ws)),q,tau,erfc(abs(mu)*sqrt(ws/2)))


def p_heterogeneity_3df(q):
    # Closed form for the upper tail of chi-square with three df.
    from math import pi
    return erfc(sqrt(q/2))+sqrt(2*q/pi)*exp(-q/2)


if __name__=='__main__':
    result=odds(rows)
    print("locking OR, CI, Q, tau squared, effect p", result)
    print("locking heterogeneity p",p_heterogeneity_3df(result[3]))
