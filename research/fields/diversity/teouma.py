"""Reanalyse public reference series. No archaeological measurements as inputs."""
import csv
import sys
import numpy as np

KEYS = "GOL XCB ASB AUB ZYB FRC PAC OBB OBH NLB NLH".split()
SERIES = ("AUSTRALI","TOLAI","HAINAN","ANYANG","GUAM","MOKAPU","MORIORI","MAORI","EASTER I")
GROUP = (0,1,2,2,3,4,4,4,4)
TABLE = np.array([[42,9,0,1,2],[4,41,2,4,3],[0,1,41,6,6],
                  [0,3,11,34,6],[2,1,5,8,38]])


def load(path):
    data = []
    with open(path,newline="") as f:
        for r in csv.DictReader(f):
            s = r["Population"]
            if s in ("N MAORI","S MAORI"):
                s = "MAORI"
            if s in SERIES:
                data.append([SERIES.index(s),int(r["Sex"]=="M")]+
                            [float(r[key]) for key in KEYS+["SOS","GLS"]])
    a = np.array(data)
    assert np.all(a[:,2:13]>0) and len(a)==707
    return a[:,0].astype(int),a[:,1],np.log(a[:,2:13]),a[:,13:]


def design(sex,x):
    size = x.mean(axis=1,keepdims=True)
    # Dropping one centred coordinate keeps all ten independent contrasts.
    shape = (x-size)[:,:-1]
    return np.column_stack((np.ones(len(x)),sex,size,shape))


def loo(x,y):
    # Equal priors. Remove each observation from its mean and pooled scatter.
    n = len(y)
    counts = np.bincount(y)
    means = np.array([x[y==j].mean(axis=0) for j in range(len(counts))])
    residual = x-means[y]
    adj = counts[y]/(counts[y]-1)
    scatter = residual.T@residual - adj[:,None,None]*residual[:,:,None]*residual[:,None,:]
    diff = x[:,None,:]-means
    diff[np.arange(n),y] *= adj[:,None]
    return np.einsum("ijk,ijk->ij",diff,diff@np.linalg.inv(scatter)).argmin(axis=1)


def benchmark(groups,sex,x,reps=2000):
    rng = np.random.default_rng(726)
    pools = [np.flatnonzero((groups==j)&(sex==s)) for j in range(5) for s in (0,1)]
    for _ in range(reps):
        take = np.concatenate([rng.choice(p,27,replace=False) for p in pools])
        y = groups[take]
        pred = loo(x[take],y)
        a = x[take]
        means = a.reshape(5,54,-1).mean(axis=1)
        u = a-means[y]
        delta = a[:,None,:]-means
        apparent = np.einsum("ijk,ijk->ij",delta,delta@np.linalg.inv(u.T@u)).argmin(axis=1)
        yield np.mean(pred==y),np.mean((pred<2)==(y<2)),np.mean(apparent==y),np.mean((apparent<2)==(y<2))


def errors(site,x,y):
    # Try sex, sex + size, sex + size + shape, and sex + shape.
    for cols in (x[:,:2],x[:,:3],x,x[:,[0,1,*range(3,x.shape[1])]]):
        e = np.empty_like(y)
        for k in np.unique(site):
            test = site==k
            beta = np.linalg.lstsq(cols[~test],y[~test],rcond=None)[0]
            e[test] = y[test]-cols[test]@beta
        yield e


def transfer(site,groups,sex,x,reps=200):
    # Test the same collection against two panels. Both exclude all test rows.
    rng = np.random.default_rng(535)
    for k in range(5,9):
        results = []
        for _ in range(reps):
            test = np.concatenate([rng.choice(pool,len(pool)//2,replace=False)
                                   for s in (0,1) if len(pool:=np.flatnonzero((site==k)&(sex==s)))])
            available = np.ones(len(x),dtype=bool)
            available[test] = False
            common = [rng.choice(np.flatnonzero((groups==j)&(sex==s)),27,replace=False)
                      for j in range(4) for s in (0,1)]
            row = []
            for keep in (available,site!=k):
                take = np.concatenate(common+[rng.choice(np.flatnonzero(
                    (groups==4)&(sex==s)&keep),27,replace=False) for s in (0,1)])
                assert not np.intersect1d(take,test).size
                a = x[take]
                means = a.reshape(5,54,-1).mean(axis=1)
                u = a-means[groups[take]]
                delta = x[test,None,:]-means
                pred = np.einsum("ijk,ijk->ij",delta,delta@np.linalg.inv(u.T@u)).argmin(axis=1)
                row.extend([np.mean(pred==4),np.mean(pred>=2)])
            results.append(row)
        yield SERIES[k], np.mean(results,axis=0)


def report(path):
    site,sex,x,y = load(path)
    z = design(sex,x)
    groups = np.array(GROUP)[site]
    print("series counts",np.bincount(site))
    print("published exact, broad blocks",TABLE.trace(),TABLE[:2,:2].sum(),TABLE[2:,2:].sum())
    draws = np.array(list(benchmark(groups,sex,z[:,3:])))
    print("LOO then training rates, 5th 50th 95th percentiles, five groups and two blocks")
    print(np.percentile(draws,[5,50,95],axis=0).round(4))
    print("collection eligible then excluded, exact and broad")
    for name,rates in transfer(site,groups,sex,z[:,3:]):
        print(name,rates.round(4))
    e = np.array(list(errors(site,z,y)))
    print("draws at least 196 correct, min max accuracy",sum(draws[:,0]>=196/270),draws[:,0].min(),draws[:,0].max())
    print("held-out RMSE mm, arch midline")
    print(np.sqrt((e**2).mean(axis=1)).round(4))
    print("fractional squared error reduction vs sex only")
    print((1-(e**2).sum(axis=1)/(e[0]**2).sum(axis=0)).round(4))
    for title,keep in [("without orbit", [0,1,2,3,4,5,6,9,10]),("without face",[0,1,2,3,5,6]),("face only",[4,7,8,9,10])]:
        d = design(sex,x[:,keep])
        sub = list(errors(site,d,y))[2]
        print(title,"vs sex only",(1-(sub**2).sum(axis=0)/(e[0]**2).sum(axis=0)).round(4))
    print("change adding shape to sex and size, by series")
    for k,s in enumerate(SERIES):
        ss = (e[:,site==k]**2).sum(axis=1)
        print(s,(1-ss[2]/ss[1]).round(4))
    print("leave one whole five-way group out, vs sex only")
    g = np.array(list(errors(groups,z,y)))
    print((1-(g**2).sum(axis=1)/(g[0]**2).sum(axis=0)).round(4))


if __name__=="__main__":
    report(sys.argv[1])
