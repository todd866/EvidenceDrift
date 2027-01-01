"""Aggregate checks for Lamalera. No household data."""
from math import ceil, exp, log, log1p
from boatledger import N, ROWS, baseline

T = 3111
M = 2088//2
S = T-2*M
D = N*(N-1)//2


def scores(d,t,m):
    s = t-2*m
    z = d-m-s
    assert min(s,z,m)>0
    def term(k,n):
        return k*log(k/n)
    edge = -2*(term(t,2*d)+term(2*d-t,2*d))
    joint = -2*(term(z,d)+term(s,2*d)+term(m,d))
    conditional = -2*(term(2*z,2*z+s)+term(s,2*z+s)+term(s,t)+term(2*m,t))
    assert abs(edge+conditional-2*joint)<1e-7
    return edge,joint,conditional


def fixed(d,t,m,u,v):
    joint = -2*(u*t+v*m-d*log1p(2*exp(u)+exp(2*u+v)))
    conditional = -2*(u*t+v*2*m-(2*d-t)*log1p(exp(u))-t*log1p(exp(u+v)))
    return joint,conditional


def witness(n,out,inc,mutual):
    # All ties touching group cross its boundary. Fill remaining outside dyads.
    cross = (mutual,out-mutual,inc-mutual)
    outside = (M-mutual,S-out-inc+2*mutual)
    assert min(*cross,*outside)>=0
    assert sum(cross)<=n*(N-n)
    assert sum(outside)<=(N-n)*(N-n-1)//2
    return cross,outside


def main():
    print("empty single mutual pairs",D-S-M,S,M)
    e,j,c = scores(D,T,M)
    print("edge joint conditional",*(f"{x:.6f}" for x in (e,j,c)))
    print("reductions percent",*(f"{100*(1-x/e):.4f}" for x in (j,c)))
    print("at printed EM coefficients",*(f"{x:.6f}" for x in fixed(D,T,M,-4.543,5.258)))
    print("role | out in | one-way out min max | min per household, max elsewhere | replies to erase guarantee")
    for name,(n,a,g,r,*_) in ROWS.items():
        x,y,_ = baseline(n,a,g,r)
        assert x[0]==x[1] and y[0]==y[1]
        out,inc = x[0],y[0]
        lo = max(0,out-inc)
        assert out+inc<=S
        witness(n,out,inc,0)
        witness(n,out,inc,min(out,inc))
        replies = max(0,ceil((lo*(N-n)-(S-lo)*n)/(N-n)))
        print(name,out,inc,lo,out,f"{lo/n:.3f}",f"{(S-lo)/(N-n):.3f}",replies)


if __name__ == "__main__":
    main()
