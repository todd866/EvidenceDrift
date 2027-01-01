"""Date palm fruit, ash and charcoal in the Gulf. No shell inputs."""
from pathlib import Path
import sys
import re
import zipfile
import xml.etree.ElementTree as ET
import numpy as np
from bahraage import BC, read, calibrate, curve, envelope, close


def span(p,r):
    # For every possible minimum i count all draws in [i,i+r],
    # subtracting draws in [i+1,i+r] to avoid double counting ties.
    c = np.pad(np.cumsum(p,axis=1),((0,0),(1,0)))
    i = np.arange(p.shape[1])
    end = c[:,np.minimum(i+1+r,p.shape[1])]
    return np.sum(np.prod(end-c[:,i],axis=0)-np.prod(end-c[:,i+1],axis=0))


def lag(a,b):
    return np.arange(1-len(a),len(a)),np.correlate(a,b,'full')


def younger(p,years):
    if years==0:
        return p
    assert p[:years].sum()<1e-10
    return np.pad(p[years:],(0,years))


def any_context(a,b,others,r):
    # Condition on both shared dates. Valid dates for the third context
    # run from max(i,j)-r to min(i,j)+r, inclusive.
    n = len(a)
    c = np.pad(np.cumsum(others,axis=1),((0,0),(1,0)))
    total = 0.
    for i in np.flatnonzero(a):
        j = np.arange(max(0,i-r),min(n,i+r+1))
        lo = np.maximum(0,np.maximum(i,j)-r)
        hi = np.minimum(n,np.minimum(i,j)+r+1)
        prob = np.clip(c[:,hi]-c[:,lo],0,1)
        total += a[i]*(b[j]@(1-np.prod(1-prob,axis=0)))
    return total


def main(root,out):
    _,char,h3 = read(root)
    with zipfile.ZipFile(root/'ware1.docx') as doc:
        tree = ET.fromstring(doc.read('word/document.xml'))
    rows = [[''.join(c.itertext()).strip() for c in r.findall('{*}tc')]
            for r in list(tree.iterfind('.//{*}tbl'))[1].findall('{*}tr')]
    stones = [tuple(map(int,re.search(r'(\d+)\s*±\s*(\d+)',r[2]).groups()))
              for r in rows if r[0]=='Dalma' and 'date stone' in r[1].lower()]
    assert stones==[(6165,55),(5830,55)]
    for name in ['intcal13','intcal20']:
        atm = curve(root,name)
        a,b,c = [calibrate(m,atm) for m in [*stones,char]]
        print(name,'AA-32032, AA-32031, charcoal outer limits BC',*envelope(a),*envelope(b),*envelope(c))
        x,y = lag(a,b)
        print('gap quantiles 2.5/50/97.5',*x[np.searchsorted(np.cumsum(y),[.025,.5,.975])])
        print('absolute gap within 30, 100, 200 | gap >300',
              *(f'{close(a,b,r):.8f}' for r in (30,100,200)),f'{y[x>300].sum():.6f}')
        for label,p in [('older',a),('younger',b)]:
            others = np.array([calibrate(m,atm) for m in h3])
            print(label,"any H3, triple 30/50/100/200",*(f"{any_context(p,c,others,r):.7f}" for r in [30,50,100,200]))
            print(label,'Bahra within 100',round(close(p,c,100),6))
            print('H3 BP, pair <=100, triple <=30/50/100/200, triple <=100 with 100 yr shift at H3 only, Bahra only, both')
            for m in h3:
                h = calibrate(m,atm)
                vals = [close(p,h,100),*[span(np.array([p,c,h]),r) for r in [30,50,100,200]],
                        *[span(np.array([p,younger(c,t),younger(h,u)]),100)
                          for t,u in [(0,100),(100,0),(100,100)]]]
                print(m[0],*(f'{v:.6f}' for v in vals))
    plot(a,b,c,calibrate(h3[3],atm),out)


def plot(a,b,c,h,out):
    import matplotlib.pyplot as plt
    fig,(ax,bx) = plt.subplots(2,1,figsize=(9,5.5))
    for i,(p,title,col) in enumerate([(a,'Dalma · older stone','#126d6b'),(b,'Dalma · younger stone','#126d6b'),
                                      (c,'Bahra · charcoal','#b15936'),(h,'H3 · ash, 6160 BP','#445e89')]):
        ax.fill_between(BC,3-i,3-i+.87*p/p.max(),color=col)
        ax.text(5720,3.2-i,title,color=col,size=9)
    ax.set(xlim=(5730,4400),xlabel='Calendar year BC',yticks=[])
    ax.set_title('When could the two fruits have grown?',loc='left',weight='bold')
    for p,label,col in [(a,'Older fruit','#126d6b'),(b,'Younger fruit','#b15936')]:
        r = np.arange(0,601,5)
        bx.plot(r,[span(np.array([p,c,h]),t) for t in r],label=label,color=col,lw=2)
    bx.set(xlabel='Maximum span of all three dates (years)',ylabel='Fraction within span',ylim=(0,1.05),xlim=(0,600))
    bx.set_title('Dalma fruit, Bahra charcoal and one H3 ash context',loc='left',weight='bold')
    bx.legend(frameon=False)
    for axis in (ax,bx):
        axis.spines[['right','top','left']].set_visible(False)
    fig.tight_layout()
    fig.savefig(out,dpi=130)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
