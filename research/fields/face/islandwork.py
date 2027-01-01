"""Model support and a deterministic recruitment experiment. See ISLANDWORK.md."""
from hashlib import sha256
from pathlib import Path
from math import exp
from itertools import product
from xml.etree import ElementTree as ET
import re
import sys
import pymupdf
from scipy.stats import chi2
from scipy.optimize import brentq

def read(root):
    for name,h in [('jej.xml','87063e1eae4f8bb5a1f57d81e906a5bbbf329d4cf32e1615193660db6e00d1c7'),
                   ('jej.pdf','3c162f3a2582e4fd85cd6cce90ddeec01bf69928cf145322e7ad8ccef3c7a463')]:
        assert sha256((root/name).read_bytes()).hexdigest()==h
    text=' '.join(''.join(p.itertext()) for p in ET.parse(root/'jej.xml').iter('p'))
    fragment=text.split('1-epoch model in which')[1].split('As measured')[0]
    terms=re.findall(r'p = ([0-9.]+) × 10−(\d)',fragment)
    assert terms==[('3.3','5'),('5.6','5'),('1.0','4')]
    assert '33% in Jeju and 7% in mainland Korea' in text
    assert '45 generations (1215 years)' in text
    with pymupdf.open(root/'jej.pdf') as doc:
        caption=doc[3].get_text().split('Supplemental Figure 4')[0]
        assert 'rs66930627' in caption and '0.021' in caption and '0.004' in caption
    return [float(a)*10**-int(b) for a,b in terms]

def support(ps):
    lr=[chi2.isf(p,k) for p,k in zip(ps,(1,2,2),strict=True)]
    scores=[2*k-x for k,x in zip((1,2,2),lr)]
    delta=[a-min(scores) for a in scores]
    raw=[exp(-d/2) for d in delta]
    return lr,delta,[v/sum(raw) for v in raw]

def child(egg,sperm):
    return ((1-egg)*(1-sperm),egg*(1-sperm)+(1-egg)*sperm,egg*sperm)

def selected(g,s):
    # Mean relative output and transmitted C fraction among gametes.
    a,b,c=g
    het=b*(1+s/2)
    hom=c*(1+s)
    return a+het+hom,(het/2+hom)/(a+het+hom)

def common(p,s=.021,n=45):
    for _ in range(n):
        p=selected(child(p,p),s)[1]
    return p

def crew(p,f,s,inherit,baseline=1.,n=45):
    # Women in both occupations and all men start with the same distribution.
    d=o=men=child(p,p)
    for _ in range(n):
        w,e=selected(d,s)
        a=f*baseline*w/(f*baseline*w+1-f) # births to working divers
        u=selected(o,0)[1]
        sperm=selected(men,0)[1]
        # Joint fraction of daughters born to divers and recruited as divers.
        joint=(1-inherit)*a*f+inherit*min(f,a)
        men=child(a*e+(1-a)*u,sperm)
        d=child((joint*e+(f-joint)*u)/f,sperm)
        o=child(((a-joint)*e+(1-f-a+joint)*u)/(1-f),sperm)
    return tuple(selected(g,0)[1] for g in (men,d,o))

def diffuse(mix,s,times=(0,5,45,500,3700),f=.1,high=.6,low=0.):
    """Two household groups. Time steps are generations. Only core mothers selected."""
    core,rest=child(high,high),child(low,low)
    for t in range(max(times)+1):
        a,b=selected(core,0)[1],selected(rest,0)[1]
        island=f*a+(1-f)*b
        if t in times:
            yield t,a,b,island,(1-f)*b/island
        if t==max(times):
            break
        effect=s(t) if callable(s) else s
        core=child(selected(core,effect)[1],(1-mix)*a+mix*island)
        rest=child(b,(1-mix)*b+mix*island)

def run(root):
    lr,delta,weights=support(read(root))
    for label,v,d,w in zip(('constant','45','259'),lr,delta,weights):
        print(label,'%.4f %.4f %.4f'%(v,d,w))
    print('one extra coefficient diagnostic %.4f'%chi2.sf(lr[1]-lr[0],1))
    corners=[support(p)[2][1] for p in product([3.25e-5,3.35e-5],[5.55e-5,5.65e-5],[.95e-4,1.05e-4])]
    print('45 weight corners %.4f %.4f'%(min(corners),max(corners)))
    start=brentq(lambda p: common(p)-.33,0,1)
    print('backcast start %.6f, start .07 gives %.6f'%(start,common(.07)))
    print('fraction, baseline, family recruitment, required s, diver and other C frequencies, endpoint at s=.021')
    for f,base,h in product([.1,.25,.5],[1.,2.],[0.,1.]):
        def sim(s):
            return crew(start,f,s,h,base)
        s=brentq(lambda v: sim(v)[0]-.33,0,5)
        print(f,base,h,'%.5f %.5f %.5f %.5f'%(s,*sim(s)[1:],sim(.021)[0]))

    print('father pool share, s, generations, core, other, island, fraction of variant copies outside core (initially core only)')
    for m,s in product([0.,.1,1.],[0.,.021]):
        for t,*vals in diffuse(m,s,low=0.):
            print(m,s,t,*('%.6f'%x for x in vals))

    print("740 active generations in 3700, father pool share .1, core, other, island, outside share")
    for label,active in [('early',lambda t:t<740),('pulses',lambda t:t%100<20),('late',lambda t:t>=2960)]:
        assert sum(active(t) for t in range(3700))==740
        _,*vals=next(diffuse(.1,lambda t:.021*active(t),(3700,)))
        print(label,*('%.6f'%x for x in vals))

if __name__=='__main__':
    run(Path(sys.argv[1]))
