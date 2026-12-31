"""Published aggregate counts only. Newcombe independent-arm intervals."""
from math import hypot
def wilson(k,n):
    z=1.95996398454
    mid=(k+z*z/2)/(n+z*z)
    half=z*(k*(1-k/n)+z*z/4)**.5/(n+z*z)
    return mid-half,mid+half

def diff(a,n,b,m):
    x,y=a/n,b/m
    l,h=wilson(a,n)
    r,s=wilson(b,m)
    return tuple(round(v*100,2) for v in
                 (x-y,x-y-hypot(x-l,s-y),x-y+hypot(h-x,y-r)))

for m,b,k in [(109,25,15),(111,18,14)]:
    n,a,j=107,40,25
    print("TADS vs",m,"early, joint, loss contrast, conditional")
    print(diff(a,n,b,m),diff(j,n,k,m),diff(a-j,n,b-k,m),diff(j,a,k,b))
    assert (a*m-b*n)-(j*m-k*n)==(a-j)*m-(b-k)*n
print("TORDIA response",diff(91,166,68,168))
assert (91-86,68-67)==(5,1)
print("assessed without recorded relapse",diff(86-20,166,67-10,168))
gaps=[diff(66+i,166,57+j,168)[0] for i in range(6) for j in range(2)]
print("six missing classifications only",min(gaps),max(gaps))
print("remission LOCF",diff(61,166,69,168))
pairs=[(a,33-a) for a in range(34)
       if abs(100*a/61-31.2)<=.1 and abs(100*(33-a)/69-20.3)<=.1]
assert pairs==[(19,14)]
print(pairs,130*(19*69-14*61)**2/(61*69*33*97))
