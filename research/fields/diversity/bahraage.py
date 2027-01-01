"""Independent, annual-grid calibration of Bahra and H3 context dates."""
from pathlib import Path
import sys
import re
import zipfile
import xml.etree.ElementTree as ET
import numpy as np

BC = np.arange(1800,6501)


def curve(root,name):
    x,y,s = np.loadtxt(root/(name+'.14c'),delimiter=',',usecols=(0,1,2),encoding='latin1').T
    assert np.all(np.diff(x)<0)
    return tuple(np.interp(BC+1949,x[::-1],col[::-1]) for col in (y,s))


def calibrate(measure,curve,delta=0,unc=0):
    a,e = measure
    mean,s = curve
    var = e**2+s**2+unc**2
    p = np.exp(-.5*(mean+delta-a)**2/var)/np.sqrt(var)
    return p/p.sum()


def envelope(p):
    order = np.argsort(-p)
    sel = order[:np.searchsorted(np.cumsum(p[order]),.954)+1]
    return np.array([BC[sel.max()],BC[sel.min()]])


def close(p,q,r):
    c = np.r_[0,np.cumsum(q)]
    i = np.arange(len(q))
    return p@(c[np.minimum(i+r+1,len(q))]-c[np.maximum(i-r,0)])


def read(root):
    with zipfile.ZipFile(root/'ware1.docx') as doc:
        tree = ET.fromstring(doc.read('word/document.xml'))
    def table(i):
        return [[''.join(c.itertext()).strip() for c in r.findall('{*}tc')]
                for r in list(tree.iterfind('.//{*}tbl'))[i].findall('{*}tr')[1:]]
    def age(s):
        return tuple(map(int,re.search(r'(\d+)\s*±\s*(\d+)',s).groups()))
    bahra = [(r[2],age(r[3]),np.array(re.findall(r'\d{4}',r[4])[:2],int))
             for r in table(2) if r[1].startswith('Marine shell')]
    charcoal, = [age(r[3]) for r in table(2) if r[1]=='Charcoal']
    h3 = [age(r[2]) for r in table(1) if r[0]=='H3']
    assert len(bahra)==33 and len(h3)==5
    return bahra,charcoal,h3


def main(root,out):
    shells,char,h3 = read(root)
    marine = curve(root,'marine13')
    air = curve(root,'intcal13')
    scenarios = [(230,65),(0,0)]
    print('lab, conventional BP, printed BC, envelope with +230 +/-65, zero, printed mass under each')
    results = []
    for lab,m,printed in shells:
        pdf = [calibrate(m,marine,*args) for args in scenarios]
        limits = np.array([envelope(p) for p in pdf])
        results.append(np.abs(limits-printed).max(1))
        print(lab,*m,*printed,*limits.flatten(),
              *(f'{p[(BC>=printed[1])&(BC<=printed[0])].sum():.4f}' for p in pdf))
    errors = np.array(results)
    for i in [0,1]:
        subset = errors[errors.argmin(1)==i]
        print('closest',scenarios[i],len(subset),'median/max endpoint errors',np.median(subset,0),subset.max(0))
    print('Bahra charcoal within 25, 100, 200 years of each H3 context, independent draws')
    for name in ['intcal13','intcal20']:
        atm = curve(root,name)
        ctrl = calibrate(char,atm)
        print(name,'Bahra charcoal',*envelope(ctrl))
        for m in h3:
            h = calibrate(m,atm)
            print(m,*envelope(h),*(f'{close(ctrl,h,r):.4f}' for r in [25,100,200]))
    targets = [calibrate(m,air) for m in h3]
    print('equal weight shell mixture, scenario, expected BC, H3 within 100 years')
    for d,s in [(230,65),(165,65),(295,65),(0,0),(0,65)]:
        mix = np.mean([calibrate(m,marine,d,s) for _,m,_ in shells],0)
        print(d,s,round(mix@BC),*(f'{close(mix,t,100):.4f}' for t in targets))
    print('number of shells matching both endpoints within 3 years by setting')
    for d,s in [(230,65),(0,0),(0,65),(230,0)]:
        limits = np.array([envelope(calibrate(m,marine,d,s)) for _,m,_ in shells])
        match = (np.abs(limits-np.array([q for _,_,q in shells]))<=3).all(1)
        print(d,s,match[:18].sum(),match[18:].sum(),'extremes',limits[:,0].max(),limits[:,1].min())
    mixed = np.mean([calibrate(m,marine,*scenarios[int(i>=18)])
                     for i,(_,m,_) in enumerate(shells)],0)
    print('mixed',round(mixed@BC),*(f'{close(mixed,t,100):.4f}' for t in targets))
    plot(shells,marine,targets,calibrate(char,air),out)


def plot(shells,marine,targets,ctrl,out):
    import matplotlib.pyplot as plt
    fig,(a,b) = plt.subplots(2,1,figsize=(10,5.4),sharex=True)
    for d,s,label,color in [(230,65,'Stated correction','#0a7775'),(0,0,'Zero local offset','#b55b2a')]:
        p = calibrate((6830,40),marine,d,s)
        a.plot(BC,p/p.max(),color=color,label=label,lw=2)
    for i,(lab,m,q) in enumerate(r for r in shells if r[1]==(6830,40)):
        a.plot(q,[1.22+i*.28]*2,color='#34415a',lw=4)
        a.text(q[0]+15,1.22+i*.28,lab,ha='right',va='center',size=9)
    a.set_title('Same shell measurement, different published intervals',loc='left',weight='bold')
    a.legend(frameon=False,loc='upper right')
    a.set_ylim(0,1.75)
    for p,m in zip(targets[2:],[6135,6160,6480]):
        b.plot(BC,p/p.max(),label=f'H3  {m} BP')
    b.fill_between(BC,ctrl/ctrl.max(),label='Bahra charcoal',color='#374762',alpha=.25)
    b.set_title('Charcoal and H3 ash contexts under atmospheric calibration',loc='left',weight='bold')
    b.legend(frameon=False,fontsize=9)
    b.set(xlim=(5900,4650),xlabel='Calendar year BC')
    for ax in (a,b):
        ax.set_ylabel('Relative density')
        ax.spines[['top','right']].set_visible(False)
    fig.tight_layout()
    fig.savefig(out,dpi=130)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
