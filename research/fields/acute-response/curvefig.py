"""Read the source raster in memory. See CURVEFIG.md for assumptions."""
import hashlib
from urllib.request import urlopen
import pymupdf
import numpy as np
from scipy.optimize import linprog
url='https://pmc-oa-opendata.s3.amazonaws.com/PMC11027333.1/tqad027f1.jpg'
raw=urlopen(url,timeout=30).read()
assert hashlib.sha256(raw).hexdigest()=='f8e81c585184304845ba4936334051dd16d5c69cb59c0a4ae30e33af8fe6dcd5'
p=pymupdf.Pixmap(raw)
assert (p.height,p.width,p.n)==(535,666,3)
a=np.frombuffer(p.samples,dtype=np.uint8).reshape(535,666,3).astype(float)
def calibrate(strip,ticks):
    index=np.arange(len(strip))
    def pos(j):
        w=np.maximum(0,245-strip.mean(1))*(abs(index-j)<=2)
        return (w@index)/sum(w)
    return np.polyfit(np.arange(len(ticks))*.1,[pos(j) for j in ticks],1)
dx,x0=calibrate(a[445],[115,201,288,374,461,547,634])
dy,y0=calibrate(a[:,89],[414,317,220,123,26])
ps=(np.arange(666)-x0)/dx
R,G,B=a.transpose(2,0,1)
gray=np.where(np.ptp(a,axis=2)<15,255-a.mean(2),0.)
print('axis calibration',dx,x0,dy,y0)
def trace(w,margin,start,end):
    z=np.maximum(w-margin,0)
    z[:145]=0
    z[411:]=0
    use=(ps>=start)&(ps<=end)&(z.sum(0)>55)
    # Discard columns with separated ink runs (e.g. a neutral overlap of coloured curves).
    ink=z>0
    use &= (np.argmax(ink,axis=0)+np.argmax(ink[::-1],axis=0)>=529)
    y=(np.arange(535)@z[:,use])/z[:,use].sum(0)
    odds=ps[use]/(1-ps[use])
    X=np.column_stack([np.ones(len(y)),odds])
    return X,y
def fit(X,y,tp,fp):
    c=np.linalg.lstsq(X,y,rcond=None)[0]
    resid=np.abs(y-y0-dy*(tp-fp*X[:,1])/2055)
    print(len(y),np.round((c-[y0,0])*2055/dy,2),np.round(np.percentile(resid,[50,95,100]),2))
    return c
def gap(d1,d2,t):
    # Minimum worst vertical deviation, with or without a forced intersection.
    a,b=d1
    c,d=d2
    X=np.block([[a,np.zeros_like(a)],[np.zeros_like(c),c]])
    y=np.r_[b,d]
    Z=np.vstack([X,-X])
    eq={} if t is None else dict(A_eq=[[1-t,t,t-1,-t,0]],b_eq=[0])
    sol=linprog([0,0,0,0,1],A_ub=np.c_[Z,-np.ones(len(Z))],b_ub=np.r_[y,-y],
                bounds=[(None,None)]*4+[(0,None)],**eq)
    assert sol.success
    return round(sol.fun,3)
def compare(x,y,c,d,t,u):
    i,s=c-d
    assert gap(x,y,u)>gap(x,y,t)
    print('intersection',round(i/(i-s),5),'minimax free, counts, prose',*[gap(x,y,v) for v in (None,t,u)])
allpts=trace(gray,32,.09,.295)
allfit=fit(*allpts,623,1432)
assert abs((allfit[0]-y0)*2055/dy-623)<2 and abs(allfit[1]*2055/dy+1432)<2
X,y=allpts
print('1236 alternative median pixel error',np.median(abs(y-y0-dy*(623-1236*X[:,1])/2055)))
for margin in (25,45,60):
    print('colour threshold',margin)
    mri=trace(R-np.maximum(G,B),margin,.22,.61)
    low=trace(G-np.maximum(R,B),margin,.22,.61)
    high=trace(B-np.maximum(R,G),margin,.22,.61)
    fit(*mri,589,353)
    l=fit(*low,590,346)
    h=fit(*high,562,201)
    compare(allpts,low,allfit,l,33/1119,.036)
    compare(low,high,l,h,28/173,.139)
