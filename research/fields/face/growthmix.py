"""Aggregate diagnostics plus synthetic examples. No individual data."""
import sys
import xml.etree.ElementTree as ET
import numpy as np


def read(path):
    doc = ET.parse(path)
    def rows(i):
        table = doc.find(f".//table-wrap[@id='T{i}']")
        return [[''.join(c.itertext()).replace('−','-') for c in r] for r in table.iter('tr')]
    data = np.array([[float(r[j]) for j in (0,2,4,6,10)] for r in rows(3)[2:]])
    fits = {r[0]:r[3] for r in rows(6)[1:]}
    if not any('81%' in ''.join(p.itertext()) and 'first component' in ''.join(p.itertext())
               for p in doc.iter('p')):
        raise ValueError('check variance target')
    return data, fits


def residual(y,x):
    return y-x@np.linalg.lstsq(x,y,rcond=None)[0]


def schools(table,weighted=False):
    n,h,w,c,p = table.T
    wt = np.sqrt(n if weighted else np.ones(len(h)))
    x = np.column_stack([np.ones(len(h)),h,w])*wt[:,None]
    r = residual(p*wt,x)
    v = residual(c*wt,x)
    frac = r@r / np.linalg.norm(residual(p*wt,wt[:,None]))**2
    partial = r@v / (np.linalg.norm(r)*np.linalg.norm(v))
    return 1-frac,partial,frac*partial**2


def gain(y,x,z):
    err = residual(y,x)
    v = residual(z,x)
    return np.sum((v@err)**2)/(v@v*np.sum(y**2))


def construct(seed=114,n=4096,share=.81,target=.014):
    # Synthetic orthogonal contrasts. H, W, C have equal pairwise correlations.
    q = np.random.default_rng(seed).normal(size=(n,16))
    q = np.linalg.qr(q-q.mean(axis=0))[0]
    rho = (3*share-1)/2
    corr = np.eye(3)*(1-rho)+rho
    h,w,c = (q[:,:3]@np.linalg.cholesky(corr).T).T
    p = h+w+c
    x = np.column_stack([h,q[:,3:6]])
    # Other model terms contribute .07 and lie along two shape directions.
    common = np.zeros((n,10))
    common[:,0] = np.sqrt(.031)*q[:,3]
    common[:,1] = np.sqrt(.039)*q[:,4]
    strength = 2*(1+rho)*target
    common += q[:,6:]*np.sqrt((1-.07-strength)/10)
    outputs = []
    for source,other in ((c,w),(w,c)):
        unique = residual(source,np.column_stack([x,other]))
        y = common.copy()
        y[:,0] -= np.sqrt(strength)*unique/np.linalg.norm(unique)
        outputs.append(y)
    return x,w,c,p,outputs


def identical(seed,n):
    # Swap the names of two exchangeable input columns in the second world.
    # The outcome is held fixed and now tracks weight unique of head size.
    x,w,c,p,ys = construct(seed,n)
    y = ys[0]
    def observe(weight,head):
        score = x[:,0]+(weight+head)
        return (np.column_stack([x,score,y]),
                residual(score,np.column_stack([x,weight]))@y[:,0])
    a,one = observe(w,c)
    b,two = observe(c,w)
    return np.array_equal(a,b),one,two


def report(path):
    d,fits = read(path)
    print('schools, listed N',len(d),int(d[:,0].sum()))
    print('shape R2',fits)
    for weighted in (False,True):
        vals = schools(d,weighted)
        loo = np.array([schools(np.delete(d,i,axis=0),weighted) for i in range(len(d))])
        print('N-weighted',weighted,'height+weight R2, partial r, added R2')
        print('all %.5f %+.5f %.5f'%vals)
        print('delete-one partial r [%+.5f,%+.5f]'%(min(loo[:,1]),max(loo[:,1])))
    x,w,c,p,ys = construct(target=float(fits['Growth PC1']))
    print('synthetic source | score given H | score given H,W | W given H | C given H | full')
    for name,y in zip(('head','weight'),ys):
        total = 1-np.sum(residual(y,np.column_stack([x,p]))**2)/np.sum(y**2)
        vals = [gain(y,x,p),gain(y,np.column_stack([x,w]),p),gain(y,x,w),gain(y,x,c),total]
        print(name,*['%.5f'%abs(v) for v in vals])
        print("first coordinate sign given H, then H and W",*[int(np.sign(residual(p,a)@y[:,0])) for a in (x,np.column_stack([x,w]))])


    for n in (128,4096,65536):
        same,a,b = identical(114,n)
        print('paired worlds',n,'identical reduced data',same,'after weight signs',int(np.sign(a)),int(np.sign(b)))


if __name__ == '__main__':
    report(sys.argv[1])
