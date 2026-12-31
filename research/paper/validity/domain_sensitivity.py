"""Exploratory omnibus comparison. Permute trial labels, never domain appearances."""
import numpy as np
from domains import DOMAINS,headings,key,read,Path,classify

def run():
    data={key(x):headings(x) for f in Path('domains').glob('*.json') for x in read(f)['studies']}
    annual=read('sample.json')
    assert len(data)==1000
    hits=classify(read('reverse.json'))
    for exclusive in (False,True):
        blocks=[]
        for year,ids in sorted(annual.items()):
            eligible=[k for k in ids if len(data[k].intersection(DOMAINS)) in ([1] if exclusive else range(1,7))]
            x=np.array([[d in data[k] for d in DOMAINS] for k in eligible],float)
            y=np.array([bool(hits[k][0]) and not hits[k][2] for k in eligible],float)
            blocks.append((x,y))
        sizes=sum(x.sum(0) for x,y in blocks)
        observed=sum(y@x for x,y in blocks)/sizes
        span=np.ptp(observed)
        rng=np.random.default_rng(261226)
        greater=0
        for _ in range(100):
            totals=sum(rng.permuted(np.tile(y,(200,1)),axis=1)@x for x,y in blocks)
            greater+=int(np.count_nonzero(np.ptp(totals/sizes,axis=1)>=span-1e-12))
        print('exclusive',exclusive,'trials',sum(len(y) for _,y in blocks),'groups',sizes.astype(int),
              'losses',np.round(observed,4),'span',round(span,5),'exceedances',greater,
              'permutation p',round((greater+1)/20001,5))
    for subset in ('absent','present'):
        ids=[k for k,h in data.items() if bool(h)==(subset=='present')]
        print('headings',subset,len(ids),*[sum(bool(hits[k][i]) for k in ids) for i in range(3)])
if __name__=='__main__':run()
