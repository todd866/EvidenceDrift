"""Feasibility of whole-percent labels from Figure 4, PMC12557746."""
use=[65,72,71,56,64,96,84,93,84,78,88,92,94,87,94,88,91]
acc=[88,96,92,94,94,100,100,100,97,100,91,97,97,100,97,100,97]


def rounds(x,n,p):
    return (2*p-1)*n <= 200*x < (2*p+1)*n


def candidates(u,v,base):
    for n in range(1,462):
        for j in range(max(1,(2*u-1)*n//200),min(n,(2*u+1)*n//200)+1):
            if not rounds(j,n,u):
                continue
            d=j if base=='used' else n
            for k in range(14):
                if rounds(d-k,d,v):
                    yield n,j,k


def solve(base, january=False):
    if base not in ('used','all'):
        raise ValueError('unknown denominator')
    # One witness per attainable triple. Monthly minima bound remaining capacity.
    groups=[list(candidates(u,v,base)) for u,v in zip(use,acc)]
    floors=[min(z[0] for z in g) for g in groups]
    states={(0,0,0):[]}
    for i,g in enumerate(groups):
        limit=461-sum(floors[i+1:])
        nxt={}
        for (a,b,c),path in states.items():
            for n,j,k in g:
                if a+n>limit:
                    break
                if c+k<=13:
                    nxt.setdefault((a+n,b+j,c+k),path+[(n,j,k)])
        states=nxt
    out={}
    for (n,j,k),path in states.items():
        if (n<461)!=january:
            continue
        for total in range(461*165//200,461*167//200+1):
            if not 0<=13-k<=total-j<=461-n:
                continue
            den=total if base=='used' else 461
            if rounds(total,461,83) and rounds(den-13,den,97):
                out.setdefault((461,total,13),path+([(461-n,total-j,13-k)] if january else []))
    return out


if __name__=='__main__':
    for base in ('used','all'):
        out=solve(base)
        print('rescan monthly',base,sorted(out), sorted(solve(base,True)))
