"""Public ANSUR surveys. Output aggregate contrasts only."""
import csv
from pathlib import Path
import sys
import numpy as np

OLD = """STATURE WEIGHT HEAD_BRTH HEAD_LNTH HEAD_CIRC BIZYGOMATIC_BRTH
MENTON_TO_NASAL_ROOT_DEP_LNTH BITR_MENTON_ARC BITR_SUBMANDIBULAR_ARC
EAR_BRTH EAR_LNTH EAR_PROTRUSION""".split()
NEW = """stature weightkg headbreadth headlength headcircumference bizygomaticbreadth
mentonsellionlength bitragionchinarc bitragionsubmandibulararc
earbreadth earlength earprotrusion""".split()


def read(root,sex,new):
    name = (['MALE.csv','FEMALE.csv'] if new else ['men.txt','women.txt'])[sex]
    rows = []
    with (Path(root)/name).open(encoding='latin1',newline='') as f:
        for r in csv.DictReader(f, delimiter=',' if new else '\t'):
            if (r['Component']=='Regular Army' if new else r['MILITARY_COMPONENT']=='1'):
                a = int(r['Age' if new else 'AGE-ANSUR88'])
                if 20<=a<=45:
                    rows.append([a]+[float(r[k]) for k in (NEW if new else OLD)])
    x = np.asarray(rows)
    if not np.all(x>0):
        raise ValueError('check nonpositive values')
    return x


def standard(x,lo=30,hi=40):
    cells = [x[x[:,0]==a,1:] for a in range(lo,hi+1)]
    if not all(map(len,cells)):
        raise ValueError('age outside shared support')
    return np.mean([np.log(c).mean(0) for c in cells],axis=0)


def boot(x,rng,n=2000):
    out = np.zeros((n,len(OLD)))
    for a in range(30,41):
        c = np.log(x[x[:,0]==a,1:])
        out += c[rng.integers(len(c),size=(n,len(c)))].mean(1)/11
    return out


def adjusted(pair):
    # Fit common slopes after removing survey by single-year age intercepts.
    cells = [np.log(x[x[:,0]==a,1:]) for x in pair for a in range(30,41)]
    z = np.vstack([c-c.mean(0) for c in cells])
    slope = np.linalg.lstsq(z[:,:2],z[:,2:],rcond=None)[0]
    change = standard(pair[1])-standard(pair[0])
    return change[2:] - change[:2]@slope


def pct(x):
    return np.expm1(x)*100


def report(root):
    rng = np.random.default_rng(12835)
    for sex,label in enumerate(('men','women')):
        pair = [read(root,sex,new) for new in (False,True)]
        print(label,'30-40 n',*[int(((x[:,0]>=30)&(x[:,0]<=40)).sum()) for x in pair])
        old,new = map(standard,pair)
        delta = new-old
        draws = boot(pair[1],rng)-boot(pair[0],rng)
        adj = adjusted(pair)
        print('measure early late percent lower upper')
        for k,name in enumerate(NEW):
            scale = 10 if k==1 else 1
            print('%s %.2f %.2f %+.2f %+.2f %+.2f' %
                  (name,np.exp(old[k])/scale,np.exp(new[k])/scale,pct(delta[k]),
                   *np.percentile(pct(draws[:,k]),[2.5,97.5])))
        print('ratio period lower upper adjusted age88 age12 narrow33-37')
        young = [standard(x,20,24)-standard(x) for x in pair]
        narrow = standard(pair[1],33,37)-standard(pair[0],33,37)
        for i,j in ((6,5),(5,2),(2,3),(7,8),(9,10),(10,6),(11,9)):
            vals = [pct(delta[i]-delta[j]),
                    *np.percentile(pct(draws[:,i]-draws[:,j]),[2.5,97.5]),
                    pct(adj[i-2]-adj[j-2]),
                    *[pct(y[i]-y[j]) for y in young],pct(narrow[i]-narrow[j])]
            print(NEW[i]+'/'+NEW[j], ' '.join('%+.2f'%v for v in vals))


if __name__ == '__main__':
    report(sys.argv[1])
