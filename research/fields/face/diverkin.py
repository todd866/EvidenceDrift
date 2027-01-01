"""Diploid selection under changing rights to work and changing partner pools."""
import numpy as np


def start(p=.02):
    return ((1-p)**2, 2*p*(1-p), p*p)


def freq(g):
    return g[1]/2 + g[2]


def step(state, h, m, s=.05, q=.1):
    a, b, c = state[0]
    x = ((1+s)*b/2 + (1+2*s)*c)/(a+(1+s)*b+(1+2*s)*c)
    y = freq(state[1])
    pool = q*x + (1-q)*y

    def births(u):
        v = (1-m)*u + m*pool
        return (1-u)*(1-v), u*(1-v)+(1-u)*v, u*v

    A, B = births(x), births(y)
    all_births = tuple(q*u+(1-q)*v for u,v in zip(A,B))
    return tuple(tuple(h*u+(1-h)*v for u,v in zip(group, all_births))
                 for group in (A,B))


def run(schedule, p=.02, s=.05, q=.1):
    state = start(p), start(p)
    for n,h,m in schedule:
        for _ in range(n):
            state = step(state,h,m,s,q)
    x,y = map(freq,state)
    return x,y,q*x+(1-q)*y


def report():
    h = np.linspace(0,1,1001)
    print("616 generations. Columns m, h, core, other, total. * grid maximum of total")
    for m in (0,.01,.05,.1,.25,.5,1):
        res = run([(616,h,m)])
        best = np.argmax(res[2])
        for i in sorted({0,500,900,990,1000,best}):
            print(f"{m:.2f} {h[i]:.3f}",*(f"{r[i]:.7f}" for r in res),
                  "*" if i==best else "-")
    print("Alternating blocks. Columns block, h1,m1,h2,m2, core, other, total")
    for block in (1,14,77,308):
        for first in (0,1):
            for mix in (0,1):
                a = (.8,.999)[first]
                b = (.8,.999)[1-first]
                u,v = (.005,.4)[mix],(.005,.4)[1-mix]
                print(block,a,u,b,v,*(f"{r:.7f}" for r in
                      run([(block,a,u),(block,b,v)]*(308//block))))


def sensitivity():
    p,s,q = (z.ravel() for z in np.meshgrid([.002,.02,.2], [.005,.02,.05,.1],
                                             [.02,.1,.25], indexing="ij"))
    print("p s q block early_closed late_closed difference")
    for n in (1,14,77,308):
        closed = (n,.999,.005)
        open_ = (n,.8,.4)
        a,b = (run(order*(308//n),p,s,q)[2] for order in
               ([closed,open_],[open_,closed]))
        for row in zip(p,s,q,a,b):
            print(*row[:3], n, *(f"{v:.9f}" for v in (*row[3:],row[3]-row[4])))
        print("summary",n,int(sum(a>b)),int(sum(a<b)),f"{np.min(a-b):.12f}",f"{np.max(a-b):.12f}")


if __name__ == "__main__":
    report()
    sensitivity()
