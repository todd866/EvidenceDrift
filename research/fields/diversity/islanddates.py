"""Reanalyse published aggregate MALDER dates, Purnomo et al. Dataset S3."""
from hashlib import sha256
from pathlib import Path
from itertools import combinations
import sys
import numpy as np
import openpyxl

SHA = '9162dae06218dd3e851a7cded0f098653846acfc4ba62205c43e02f9c8b7781a'
WEST = {'South Sulawesi','Daa','Manggarai','Bena','Alor','Lembata','Rote'}


def read(path):
    if sha256(Path(path).read_bytes()).hexdigest()!=SHA:
        raise ValueError('unexpected workbook')
    sheet = openpyxl.load_workbook(path,read_only=True,data_only=True).active
    table = {}
    for i,r in enumerate(list(sheet.values)[3:],1):
        if r[1]:
            key = r[1]
            assert key not in table
            table[key] = {}
        pair = tuple(sorted(r[3:5]))
        assert i==r[0] and pair not in table[key] and r[10]>0
        assert abs(27*r[7]-r[9])<1e-7 and abs(27*r[8]-r[10])<1e-7
        table[key][pair] = r[9],r[10],r[5]
    return table


def summarize(name,values):
    t,se,p = values.T
    ok = t>2.576*se
    print(name,len(t),'p>.05',sum(p>.05),'under 3500',sum(t<3500),
          'lower99 positive',sum(ok),'both time screens',sum(ok & (t<3500)),
          'upper95 under',sum(t+1.96*se<3500))


def decomposition(t):
    x = t-t.mean()
    target = np.broadcast_to(x.mean(1)[:,None],x.shape)
    proxy = np.broadcast_to(x.mean(0),x.shape)
    shares = np.array([np.sum(a*a) for a in (target,proxy,x-target-proxy)])/np.sum(x*x)
    np.testing.assert_allclose(shares.sum(),1)
    return 100*shares


def contrasts(t,se):
    wins = strong = 0
    for a,b in combinations(range(len(t)),2):
        d = t[a]-t[b]
        if (d<0).all() or (d>0).all():
            wins += 1
            if (abs(d)>1.96*(se[a]+se[b])).all():
                strong += 1
    return wins,strong


def two_pulses(dates,step,young=1000,old=3000):
    """Positive mixtures matching the slope between one and two steps."""
    a,b = np.exp(-step*np.array([young,old])/27)
    z = np.exp(-step*dates/27)
    assert np.all((b<z)&(z<a))
    # fraction of the signal at distance step from the younger pulse
    w = (z-b)/(a-b)
    fraction = (w/a)/(w/a+(1-w)/b)
    y = [fraction*a**k+(1-fraction)*b**k for k in (1,2,3)]
    np.testing.assert_allclose(-27*np.log(y[1]/y[0])/step,dates)
    later = -27*np.log(y[2]/y[1])/step
    return fraction,later


def report(table):
    full = np.array([v for g in table.values() for v in g.values()])
    print('P range',min(full[:,2]),max(full[:,2]))
    summarize('all',full)
    targets = {k:v for k,v in table.items() if k not in ('Keerom','Sorong')}
    rows = np.array([v for g in targets.values() for v in g.values()])
    summarize('Wallacea',rows)
    for k,g in targets.items():
        for pair,(date,se,p) in g.items():
            if date>=3500:
                print('older',k,*pair,f'{date:.2f} +/- {se:.2f} SE',p)
    shared = sorted(set.intersection(*(set(g) for g in targets.values())))
    assert len(shared)==8 and len(targets)==14
    common = np.array([[g[pair] for pair in shared] for g in targets.values()])
    summarize('shared',common.reshape(-1,3))
    t,se,_ = common.transpose(2,0,1)
    for years in (25,27,30,32):
        print('generation',years,'point below 3500 all Wallacea / shared',
              sum(rows[:,0]*years/27<3500),np.sum(t*years/27<3500))
    print('variation % target pair residual',*(f'{v:.3f}' for v in decomposition(t)))
    drops = [decomposition(np.delete(t,i,0))[0] for i in range(len(t))]
    print('omit one target range %',f'{min(drops):.3f}',f'{max(drops):.3f}')
    print('ordered, clear across all pairs',*contrasts(t,se))
    west = np.array([k in WEST for k in targets])
    assert west.sum()==7
    diff = t[west].mean(0)-t[~west].mean(0)
    print('west minus east yr min mean max',*(f'{v:.1f}' for v in [diff.min(),diff.mean(),diff.max()]))
    print('west/east split % of total',f'{100*t.size*diff.mean()**2/4/np.sum((t-t.mean())**2):.3f}')
    means = t.mean(1)
    for step in (.005,.01,.02):
        weight,later = two_pulses(means,step)
        lo,hi = weight.min(),weight.max()
        print('toy step cM',100*step,'young weight range',f'{lo:.3f}',f'{hi:.3f}',
              'next interval drop years',f'{min(means-later):.1f}',f'{max(means-later):.1f}')
    for k,y in zip(targets,t):
        print(k,*(f'{v:.1f}' for v in [y.min(),y.mean(),y.max()]))


if __name__ == '__main__':
    report(read(sys.argv[1]))
