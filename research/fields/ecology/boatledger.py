"""Necessary score checks for the binary directed networks in Nolin (2012)."""
from math import exp, sqrt, ceil, floor, log

N = 317
# Group size, baseline intercept/give/receive, adjusted intercept/give/receive,
# sender and recipient share coefficients, mutual term.
ROWS = {
    "boat": (25,-3.592,.963,.390,-4.993,-.567,-.245,.150,-.076,5.617),
    "harpoon": (36,-3.529,.512,.142,-5.031,-.404,-.269,.170,-.083,5.622),
    "carpenter": (19,-3.511,.652,.265,-5.004,-.075,-.007,.175,-.087,5.596),
    "official": (13,-3.542,1.030,.618,-4.996,-.523,-.074,.165,-.088,5.591),
    "wealth": (32,-3.505,.245,.325,-5.032,-.268,-.438,.184,-.095,5.622),
}


def baseline(n,a,g,r):
    def score(d):
        logistic = lambda x: 1/(1+exp(-x))
        outside = N-n
        both = n*(n-1)*logistic(a+g+r+3*d)
        cross = [n*outside*logistic(a+t+2*d) for t in (g,r)]
        return (*[x+both for x in cross],
                sum(cross)+both+outside*(outside-1)*logistic(a+d))
    return [(ceil(lo),floor(hi)) for lo,hi in zip(score(-.0005),score(.0005))]


def moment(k,t,sd):
    # Upper bound on sum exp(t*shares) over any k households.
    if not k:
        return 0
    assert t>0
    radius = sqrt(N)*sd
    z = t*radius
    return exp(t*2.985)*(k + t*sd*sqrt(k*(N-k)) + exp(z)-1-z)


def caps(n,a,g,r,b,c,m,sd=.815):
    # Coefficient rounding outward, shares nonnegative.
    a,g,r,b,c,m = [v+.0005 for v in (a,g,r,b,c,m)]
    assert c<0 and b+c>0
    f = lambda k,t: moment(k,t,sd)
    h = b+c
    # Ignore nonpositive share term on receiver in one-way weight.
    # Include self-pairs to upper bound all three sums.
    mutual = exp(2*a+g+r+m)*f(n,h)*(f(N,h)+max(0,exp(g+r)-1)*f(n,h))
    out = exp(a+g)*f(n,b)*(N+n*max(0,exp(r)-1))
    inc = exp(a+r)*n*(f(N,b)+max(0,exp(g)-1)*f(n,b))
    # Cross-group net flow only. Mutual pairs cancel exactly.
    return out+mutual,inc+mutual,exp(a+g)*(N-n)*f(n,b)


def refit(n,out,inc,total=3111):
    # one free within-group expected edge count, zero interaction in logits
    other = N-n
    lo,hi = 0,min(out,inc,n*(n-1))
    for _ in range(60):
        q = (lo+hi)/2
        cells = [(total-out-inc+q,other*(other-1)),(out-q,n*other),
                 (inc-q,n*other),(q,n*(n-1))]
        a,b,c,d = [log(x/(size-x)) for x,size in cells]
        if a+d>b+c:
            hi=q
        else:
            lo=q
    ll = sum(x*log(x/size)+(size-x)*log(1-x/size) for x,size in cells)
    return a,b-a,c-a,6-2*ll


def report():
    for label,(n,a,g,r,*adjusted) in ROWS.items():
        out,inc,total = baseline(n,a,g,r)
        assert total[0]<=3111<=total[1]
        print(label,"baseline out in total",out,inc,total,"net minimum",out[0]-inc[1])
        assert out[0]==out[1] and inc[0]==inc[1]
        fit = refit(n,out[0],inc[0])
        assert all(abs(u-v)<.0005 for u,v in zip(fit,(a,g,r)))
        print("refit",*(f"{v:.5f}" for v in fit))
        print("mean recipients group, others",f"{out[0]/n:.3f}",f"{(3111-out[0])/(N-n):.3f}")
        for sd in (.815,1.2):
            for flip in (False,True):
                args = adjusted.copy()
                if flip:
                    index = 2 if label=="wealth" else 1
                    args[index] *= -1
                top = caps(n,*args,sd=sd)
                print("SD",sd,"give receive",*args[1:3],"upper out in net",*(f"{v:.1f}" for v in top))


if __name__ == "__main__":
    report()
