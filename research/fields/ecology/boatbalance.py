"""Necessary moment checks on aggregate Lamalera reporting scenarios."""
from boatrecall import N,U,fit,product,F
from boatledger import ROWS,baseline

def gap():
    out,inc,_ = baseline(*ROWS['boat'][:4])
    assert out[0]==out[1] and inc[0]==inc[1]
    return out[0]-inc[0]


def limits(x,y,w):
    row = fit(x,y,w)
    if row is None:
        return None
    t,a,b,m,loss = row
    if not (0<=m<=t and min(a,b)>=.55):
        return None
    g = x+y-x*y
    d = a+b-a*b-g
    assert abs(g*N+d*t-U)<1e-7
    # A one-way edge has endpoint degree sums at most 631 and at least 1.
    return m/t,d*(t-m),630*d*d*(t-m),loss.index(min(loss))


def grid(w):
    for i,j in product(range(100),repeat=2):
        v = limits(i/10000,j/10000,w)
        if v:
            yield v


def main():
    delta = gap()
    floor = 316*(8.255**2-4.485**2)
    print('boat gap',delta,'degree contrast floor',round(floor,4),
          'ceiling',round(1-delta/U,6))
    for f,k in [(2,0),(4,0),(6,5),(6,8)]:
        r,c,v,_ = limits(F(f,1000),F(f,1000),F(k,10))
        print(f,k/10,'mutual, gap cap, contrast cap',*(round(float(x),4) for x in (r,c,v)))
    for w in (0,.5,.8,1):
        rows = list(grid(w))
        varied = [v for v in rows if v[2]>=floor]
        print('coupling',w,'base',len(rows),'variation',len(varied))
        for tolerance in (0,25,50,100):
            kept = [v for v in varied if v[1]+tolerance>=delta]
            print('slack',tolerance,'remaining',len(kept),'mutual range',
                  round(min(kept)[0],5),round(max(kept)[0],5),
                  'best',*[sum(r[3]==i for r in kept) for i in range(4)])


if __name__=='__main__':
    main()
