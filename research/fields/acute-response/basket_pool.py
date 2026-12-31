"""Conditional inverse reconstruction. No individual records."""
import numpy as np
from itertools import product
from math import exp, log, sqrt
Z=1.95996398454

def tables(n,m):
    # Exclude both-zero and both-all-event studies. Apply half correction
    # to every cell of a study with a single zero in the 2 by 2 table.
    t=np.array([(a,c) for a,c in product(range(n+1),range(m+1))
                if (a,c) not in [(0,0),(n,m)]])
    a,c=t.T
    h=np.where((a*c*(n-a)*(m-c))==0,.5,0.)
    A,C,N,M=a+h,c+h,n+2*h,m+2*h
    y=np.log(A*M/(C*N))
    v=1/A-1/N+1/C-1/M
    return t,np.stack([y,v,1/v,y/v,y*y/v,1/v**2,A*M/(N+M),C*N/(N+M)],axis=1)

def search():
    t,u=tables(18,17)
    s,v=tables(23,23)
    b,z=tables(31,27)
    r=np.repeat(u,len(v),axis=0)
    p=np.tile(v,(len(u),1))
    W,Y,S,B,X,D=(r+p)[:,2:].T
    for k,(y,var,w,wy,sy,ww,x,d) in enumerate(z):
        T=W+w
        M=np.log((X+x)/(D+d))
        Q=S+sy-2*M*(Y+wy)+M*M*T
        # 62.5 <= 100*(1-2/Q) <= 63.5
        ix=np.flatnonzero((Q>=2/.375)&(Q<=2/.365))
        tau=(Q[ix]-2)/(T[ix]-(B[ix]+ww)/T[ix])
        a1=1/(r[ix,1]+tau)
        a2=1/(p[ix,1]+tau)
        a3=1/(var+tau)
        tot=a1+a2+a3
        mu=(a1*r[ix,0]+a2*p[ix,0]+a3*y)/tot
        h=Z/np.sqrt(tot)
        keep=(np.round(np.exp(mu),2)==1.12)&(np.round(np.exp(mu-h),2)==.23)&(np.round(np.exp(mu+h),2)==5.38)
        for j in ix[keep]:
            yield (tuple(map(int,t[j//len(v)])),tuple(map(int,s[j%len(v)])),tuple(map(int,b[k])))
if __name__=='__main__':
    found=list(search())
    print(len(found),found[:20])

def pool(rows):
    iv=[]
    X=D=0
    for a,n,c,m in rows:
        if min(a,n-a,c,m-c)==0:
            a,n,c,m=a+.5,n+1,c+.5,m+1
        X+=a*m/(n+m)
        D+=c*n/(n+m)
        iv.append((log(a*m/(n*c)),1/a-1/n+1/c-1/m))
    w=sum(1/v for _,v in iv)
    q=sum((y-log(X/D))**2/v for y,v in iv)
    tau=max(0,(q-len(iv)+1)/(w-sum(1/v**2 for _,v in iv)/w))
    W=sum(1/(v+tau) for _,v in iv)
    mu=sum(y/(v+tau) for y,v in iv)/W
    h=Z/sqrt(W)
    return tuple(round(exp(a),2) for a in (mu,mu-h,mu+h))+(round(100*max(0,1-(len(iv)-1)/q)),)

def longs():
    for n in range(73,242): # n <= 241 and m <= 250
        m=323-n
        t,z=tables(n,m)
        h=Z*np.sqrt(z[:,1])
        y=z[:,0]
        ok=(np.exp(y).round(2)==.97)&(np.exp(y-h).round(2)==.83)&(np.exp(y+h).round(2)==1.13)
        for a,c in t[ok].tolist():
            yield (a,n,c,m)

if __name__=='__main__':
    assert found==[((10,4),(0,5),(4,2))]
    other=[(10,18,4,17),(0,23,5,23)]
    orig=other+[(4,31,2,27)]
    assert pool(orig)==(1.12,.23,5.38,63)
    matches=[l for l in longs() if pool(orig+[l])==(1.18,.55,2.50,54)]
    print('long',len(matches),matches[:5])
    for b in [(4,31,2,27),(5,41,3,44),(13,41,11,44),None]:
        rows=other+([b] if b else [])
        res=sorted(set(pool(rows+[l]) for l in matches))
        print(b,pool(rows),len(res),res[:4],res[-1:])
        assert len(matches)==313
        assert all(lo<1<hi for _,lo,hi,_ in res)
        if b and b[1]==41:
            print('overall limits',[(min(u),max(u)) for u in zip(*res)])

def emergency():
    # Independent cross-check on the same denominator choices, Analysis 1.7,
    # inverse variance with I² displayed as zero.
    t,u=tables(18,17)
    s,v=tables(31,27)
    y,z=u[:,0,None],v[:,0]
    w,r=u[:,2,None],v[:,2]
    q=(y-z)**2/(u[:,1,None]+v[:,1])
    tau=np.maximum(0,(q-1)*(u[:,1,None]+v[:,1])/2)
    a=1/(u[:,1,None]+tau)
    b=1/(v[:,1]+tau)
    mu=(a*y+b*z)/(a+b)
    h=Z/np.sqrt(a+b)
    ok=(q<1/.995)&(np.exp(mu).round(2)==.88)&(np.exp(mu-h).round(2)==.37)&(np.exp(mu+h).round(2)==2.11)
    return [(t[i].tolist(),s[j].tolist()) for i,j in zip(*np.where(ok))]
if __name__=='__main__':
    print('emergency',emergency()[:15],len(emergency()))
