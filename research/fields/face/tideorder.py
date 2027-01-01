"""Two habitats, two loci. Each row is 00, 01, 10, 11."""
from itertools import permutations, product
from math import exp

def local(x,s,t,r):
    a,b,c,d=x
    b*=exp(t)
    c*=exp(s)
    d*=exp(s+t)
    z=a+b+c+d
    flux=r*(a*d-b*c)/z
    return ((a-flux)/z,(b+flux)/z,(c+flux)/z,(d-flux)/z)

def share(a,b,f):
    return tuple(f*x+(1-f)*y for x,y in zip(a,b))

def phase(k,cost=0.,scale=1.):
    # Coastal P, W and inland P, W per-copy log contributions, mixing.
    return {'W':(-cost,.012,.004,-.003,.002*scale),
            'P':(.013,-.003,.004,-.003,.002*scale),
            'E':(0.,0.,0.,0.,.08*scale),
            'N':(0.,0.,0.,0.,.01*scale)}[k]

def history(order,r=.5,cost=0.,scale=1.,length=100,tail=20,f=.6,archive=None):
    a=b=(.25,)*4
    for k in order+'N':
        s,t,u,v,m=phase(k,cost,scale)
        for _ in range(tail if k=='N' else length):
            a,b=local(a,s,t,r),local(b,u,v,r)
            g=share(a,b,f)
            a,b=share(g,a,m),share(g,b,m)
            if archive is not None:
                archive.append((a,b))
    return a,b

def stats(x):
    a,b,c,d=x
    return c+d,b+d,d,a*d-b*c

def observed(a,b,recovery=.05,f=.6):
    return share(a,b,f*recovery/(f*recovery+1-f))

def show(row):
    return ' '.join('%.6f'%x for x in row)

orders=[''.join(p) for p in permutations('WPE')]
def run():
    print('cost r order shore P W inland P W pooled P W PW D recovered P W PW D')
    for cost,r,order in product((0.,.013),(.5,0.),orders):
        a,b=history(order,r,cost)
        print(cost,r,order,show(stats(a)[:2]+stats(b)[:2]+stats(share(a,b,.6))+stats(observed(a,b))))
    print('cost r scale phase length pooled P range W range D range, sign flips for P W D across six orders (recovered versus pooled)')
    for cost,r,scale,length in product((0.,.013),(.5,.01,0.),(0.,.25,1.,2.),(25,100,250)):
        rows=[history(k,r,cost,scale,length) for k in orders]
        allstats=[stats(share(a,b,.6)) for a,b in rows]
        sample=[stats(observed(a,b)) for a,b in rows]
        ranges=[]
        flips=[]
        for i,base in [(0,.5),(1,.5),(3,0.)]:
            v=[x[i] for x in allstats]
            ranges.extend([min(v),max(v)])
            flips.append(sum((x[i]-base)*(y[i]-base)<-1e-14 for x,y in zip(allstats,sample)))
        print(cost,r,scale,length,show(ranges),*flips)
    print('PEW free recombination, no cross-cost, local D, mixing term, critical recovery')
    a,b=history('PEW')
    p,w,_,x=stats(a)
    q,v,_,y=stats(b)
    print(show([x,y,.24*(p-q)*(w-v),.4*(.5-v)/(.6*(w-.5))]))
    print('time-averaged W recovery by last 20,100,320 generations, and full 320 population average')
    for k in orders:
        archive=[]
        history(k,archive=archive)
        print(k,show([sum(stats(observed(a,b))[1] for a,b in archive[-n:])/n for n in (20,100,320)]+
                     [sum(stats(share(a,b,.6))[1] for a,b in archive)/320]))
    print('repeated WPE permutations, 12 cycles of 100 generations per phase plus one common tail')
    for cost in (0.,.013):
        for k in orders:
            a,b=history(k*12,cost=cost)
            print(cost,k,show(stats(share(a,b,.6))[:2]+stats(observed(a,b))[:2]))
if __name__=='__main__':
    run()
