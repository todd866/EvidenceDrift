"""Sensitivity analysis of Figure 3. Reads the pinned public row transcription."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from math import sqrt
from pathlib import Path
import runpy

path=Path(__file__).with_name('climbrows.py')
assert sha256(path.read_bytes()).hexdigest()=='abd6a9e35c81ec4a0a9ca50c681e669a5b801dfb15e22a2087a6a3f3a661f7e5'
with redirect_stdout(StringIO()):
    source=runpy.run_path(str(path))
groups=[list(map(source['effect'],group)) for group in source['mental']]
# One-based rows within each study where higher is taken as better.
high=[{1,2,3},{1,3,5},{1,3,7,8},{1,4,9,10}]
aligned=[[(-g if i in h else g,v) for i,(g,v) in enumerate(rows,1)]
         for rows,h in zip(groups,high)]
assert [len(x) for x in groups]==[3,5,8,11]

def weights(rows):
    w=[1/v for g,v in rows]
    m=sum(a*g for a,(g,v) in zip(w,rows))/sum(w)
    q=sum(a*(g-m)**2 for a,(g,v) in zip(w,rows))
    tau=max(0,(q-len(rows)+1)/(sum(w)-sum(a*a for a in w)/sum(w)))
    return [1/(v+tau) for g,v in rows]

def average(rows,w):
    return sum(a*g for a,(g,v) in zip(w,rows))/sum(w)

def combine(group,rho):
    g,v=zip(*group)
    k=len(v)
    variance=((1-rho)*sum(v)+rho*sum(map(sqrt,v))**2)/k**2
    return sum(g)/k,variance

def report(blocks,rho):
    rows=[combine(block,rho) for block in blocks]
    w=weights(rows)
    m=average(rows,w)
    scale=max(1,sum(a*(g-m)**2 for a,(g,v) in zip(w,rows))/3)
    half=3.182446305284263*sqrt(scale/sum(w)) # modified Knapp-Hartung, df=3
    return [round(x,4) for x in (m,m-half,m+half)]

w=weights(sum(groups,[]))
assert abs(average(sum(groups,[]),w)+.10760)<.00001
print('fixed weights, raw and aligned',*[average(sum(b,[]),w) for b in (groups,aligned)])
print('aligned independent rows',source['pool'](sum(aligned,[])))
print('study means',[combine(b,0)[0] for b in aligned])
alternative=[b.copy() for b in aligned]
g,v=alternative[2][2]
alternative[2][2]=(-g,v)
print('d2 reversed, fixed weights',average(sum(alternative,[]),w))
for rho in (0,.25,.5,.75,1):
    print(rho,report(aligned,rho),report(alternative,rho))
for name,blocks in [('printed',groups),('aligned',aligned),('alternative',alternative)]:
    q=source['pool'](sum(blocks,[]))[-1]
    print(name,'Q, conventional I2',q,max(0,1-26/q))
    if name!='printed':
        for rho in (0,.25,.5,.75,1):
            rows=[combine(b,rho) for b in blocks]
            assert abs(source['pool'](rows)[0]-report(blocks,rho)[0])<.000051
            assert report(blocks,rho)[1]<0<report(blocks,rho)[2]
        print('normal interval at .5',source['pool']([combine(b,.5) for b in blocks])[:3])
assert round(average(sum(aligned,[]),w),3)==-.459
