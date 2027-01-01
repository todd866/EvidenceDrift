"""Calendar-age sensitivity for dated contexts, not an arrival model."""
from pathlib import Path
import sys
import hashlib
import openpyxl
import numpy as np

FILES={'marine20.14c':'3ce3741050016b6febeced357c334df39cf75356c28d4ae8e1c935be5ee3f168',
       'shcal20.14c':'e214d987bc4dbddfbc91c0aca4573a71db22a17c93d8bc55fa609bb58ae39b0d',
       'pots.xlsx':'b44762f436a814bb5cc49e4f0221966f3e5222ad1f41779e713dd8b0a8ab666f'}
Y=np.arange(4001)
D=8033.
X,W=np.polynomial.hermite.hermgauss(15)
X=X*np.sqrt(2)
W=W/np.sqrt(np.pi)

def load(root):
    for name,digest in FILES.items():
        if hashlib.sha256((root/name).read_bytes()).hexdigest()!=digest:
            raise ValueError('check version '+name)
    curves=[]
    for name in ['shcal20.14c','marine20.14c']:
        data=np.loadtxt(root/name,delimiter=',',usecols=(0,1,2))[::-1]
        assert data[0,0]==0 and data[-1,0]>=Y[-1] and np.all(np.diff(data[:,0])>0)
        curves.extend(np.interp(Y,data[:,0],col) for col in data.T[1:])
    dates=[]
    for r in openpyxl.load_workbook(root/'pots.xlsx',read_only=True,data_only=True)['Database'].values:
        if r[10]!='Ceramic':
            continue
        f,s={'100% atmospheric':(0,0),'100% marine':(1,0),
             '52 ± 9% marine':(.52,.09),'59.8 ± 7.5% marine':(.598,.075)}[r[20]]
        dates.append((r[1],r[13],r[17],r[18],f,s))
    assert len(dates)==27 and len({r[0] for r in dates})==13
    return curves,dates

def age(curves,r,sd,f,fs=0,dr=-126,ds=29):
    a,sa,m,sm=curves
    # Mix in activity space and propagate independent errors to first order.
    terrestrial=np.exp(-a/D)
    marine=np.exp(-(m+dr)/D)
    likelihood=np.zeros_like(a,dtype=float)
    points=[(f,1.)] if fs==0 else zip(f+fs*X,W)
    for x,w in points:
        if not 0<=x<=1:
            continue
        mix=(1-x)*terrestrial+x*marine
        marine_weight=x*marine/mix
        var=sd**2+((1-marine_weight)*sa)**2+marine_weight**2*(sm**2+ds**2)
        likelihood+=w*np.exp(-.5*(r+D*np.log(mix))**2/var)/np.sqrt(var)
    return likelihood/likelihood.sum()

def interval(p):
    return tuple(int(i) for i in np.searchsorted(np.cumsum(p),[.023,.5,.977]))

def older(p,others,lead=0):
    # Larger BP means earlier. Strictly earlier than all by >lead calendar years.
    cdf=np.prod([np.cumsum(q) for q in others],axis=0)
    return float(p[lead+1:]@cdf[:len(p)-1-lead])

def certificate(targets,others,lead):
    # For threshold t, require target BP > t + lead, all comparators <= t.
    failure=sum(np.cumsum(p)[lead:] for p in targets)
    for q in others:
        failure += np.r_[np.cumsum(q[::-1])[::-1][1:],0][:len(failure)]
    t=int(failure.argmin())
    return t,float(failure[t])

def run(root):
    curves,dates=load(root)
    print('context, lab, median and central limits listed low/median/high BP')
    pots=[age(curves,*row[2:]) for row in dates]
    for row,p in sorted(zip(dates,pots),key=lambda z:-interval(z[1])[1])[:6]:
        print(row[0],row[1],interval(p))
    print('Galheta Beta 280010 atmospheric, local half-marine')
    print(interval(age(curves,1360,40,0)),interval(age(curves,1360,40,.5,0,-87,38)))
    print('marine fraction, BP low/median/high, mass >1200, >1300, earlier than all 27, >100 yr before all, earlier excluding two SD180 charcoals, earlier than all collagen contexts')
    for f,fs in [(0,0),(.25,0),(.5,0),(.52,.09),(.75,0),(1,0)]:
        p=age(curves,1498,23,f,fs)
        values=[p[1201:].sum(),p[1301:].sum(),older(p,pots),older(p,pots,100),
                older(p,[q for q,r in zip(pots,dates) if r[3]!=180]),
                older(p,[q for q,r in zip(pots,dates) if 0<r[4]<1])]
        print(f,fs,interval(p),*(f'{v:.4f}' for v in values))
    print('mass in published atmospheric ranges, Beta 280010 and MAMS 28359')
    print(round(float(age(curves,1360,40,0)[1176:1348].sum()),4),
          round(float(age(curves,1498,23,0)[1313:1407].sum()),4))
    print('ceramic context collagen count',sum(0<r[4]<1 for r in dates))
    print('middle pair, full marine end member')
    pair=[]
    for a,s in [(2145,23),(2203,24)]:
        p=age(curves,a,s,1)
        pair.append(p)
        print(a,interval(p))
    t,fail=certificate(pair,pots,100)
    print('joint threshold',t,'union failure bound',round(fail,6))
    print('components',*(round(float(p[:t+101].sum()),6) for p in pair),
          round(float(sum(q[t+1:].sum() for q in pots)),6))
    print('shared fixed local offset, 52 +/- 9%, >1200, earlier than all, >100 yr before all')
    for dr in [-155,-126,-97,-87]:
        p=age(curves,1498,23,.52,.09,dr,0)
        group=[age(curves,*r[2:],dr,0) for r in dates]
        print(dr,interval(p),*(f'{v:.4f}' for v in [p[1201:].sum(),older(p,group),older(p,group,100)]))

if __name__=='__main__':
    run(Path(sys.argv[1]))
