"""One paired contribution per person, regardless of partition count."""
import numpy as np
from rule_value import load as compete, logistic, choice, gain
from transport import load, SOURCES, bounds


def forecasts(a,y,x,seed):
    rng=np.random.default_rng(seed)
    folds=np.empty(len(a),int)
    for arm in (0,1):
        ids=rng.permutation(np.flatnonzero(a==arm))
        folds[ids]=np.arange(len(ids))%5
    out=np.full((3,len(a),2),np.nan)
    for k in range(5):
        test=folds==k
        use=~test & (y>=0)
        out[0,test]=[y[use & (a==arm)].mean() for arm in (0,1)]
        for j in (1,2):
            out[j,test]=logistic(x[use],a[use],y[use],x[test],j==2)
    if not np.isfinite(out).all():
        raise ValueError("incomplete prediction")
    return out


def evaluate(a,y,x,seeds=range(2000,2020)):
    fits=np.array([forecasts(a,y,x,i) for i in seeds])
    ref,mu,p=fits.mean(axis=0)
    picks=np.array([choice(q) for q in fits[:,2]])
    votes=picks.mean(axis=0)
    yield '25-75%, mean pair disagreement', [
        sum((votes>=.25)&(votes<=.75)),(2*votes*(1-votes)).mean()]
    action=choice(p)
    yield 'n,unknown,unstable,choose1', [len(y),sum(y<0),sum(np.ptp(picks,axis=0)>0),action.sum()]
    def err(q,v):
        return (q[np.arange(len(a)),a]-v)**2
    for name,q in [('means',ref),('add',mu),('zero',None),('one',None)]:
        if q is not None:
            yield 'loss '+name,bounds(y,lambda v:err(p,v)-err(q,v))
        delta=action-(choice(q) if q is not None else int(name=='one'))
        yield 'value '+name,[sum(delta!=0),*(100*t for m in (mu,ref)
            for t in bounds(y,lambda v:gain(a,v,delta,m)))]


def datasets():
    a,Y,x=compete()
    for i,key in enumerate(['birth','pregnancy']):
        yield key,(a,Y[:,i],x)
    for name in SOURCES:
        yield name,load(name)


if __name__=='__main__':
    for name,data in datasets():
        print(name)
        for label,row in evaluate(*data):
            print(label,*np.round(row,6))
