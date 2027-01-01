"""Reconstruct the mtrank antidepressant tutorial with independent Python code."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from urllib.request import urlopen
import re
import numpy as np
import pymupdf
import rdata
from scipy.linalg import block_diag
from scipy.optimize import minimize
from scipy.special import softmax, logsumexp

root='https://raw.githubusercontent.com/cran/mtrank/7adaae1a5fafa117b4ad60f7baf7eed767edefaf/'
data=urlopen(root+'data/antidepressants.rda',timeout=40).read()
assert sha256(data).hexdigest()=='63113a06752dbc1b51b01032d8dcbcca228c88347e61393ae308cbd2c1562c19'
df=rdata.read_rda(BytesIO(data))['antidepressants']
pdf=Path(argv[1]).read_bytes() if len(argv)>1 else urlopen('https://cran.r-project.org/web/packages/mtrank/vignettes/mtrank.pdf',timeout=40).read()
assert sha256(pdf).hexdigest()=='f31563f933ae794c4a8c0ad089ec840244bf9acc2da6980e79ac54b82a36602f'
doc=pymupdf.open(stream=pdf,filetype='pdf')
text=doc[2].get_text().replace('−','-')
drugs=sorted(df.drug_name.unique())
n=len(drugs)
I,J=np.triu_indices(n,1)
eye=np.eye(n)[:,:-1]
pairs=eye[I]-eye[J]
def fit(skip):
    xs,ys,vs,hs=[],[],[],[]
    for key,g in df.groupby('studyid'):
        if key==skip:continue
        x=g.responders.to_numpy(float)
        y=g.ntotal.to_numpy(float)-x
        if min(x.min(),y.min())==0:x+=.5;y+=.5
        v=1/x+1/y
        l=np.log(x/y)
        d=eye[[drugs.index(t) for t in g.drug_name]]
        xs.append(d[1:]-d[0])
        ys.extend(l[1:]-l[0])
        vs.append(np.diag(v[1:])+v[0])
        hs.append((np.eye(len(v)-1)+1)/2)
    X=np.vstack(xs)
    y=np.array(ys)
    V,H=block_diag(*vs),block_diag(*hs)
    W=np.linalg.inv(V)
    WX=W@X
    P=W-WX@np.linalg.inv(X.T@WX)@WX.T
    tau2=max(0,(y@P@y-len(y)+n-1)/np.trace(P@H))
    W=np.linalg.inv(V+tau2*H)
    cov=np.linalg.inv(X.T@W@X)
    b=cov@X.T@W@y
    def est(z):return z@b,np.sqrt(np.sum((z@cov)*z,axis=1))
    if skip is None:
        z=np.array([eye[drugs.index('Bupropion')]-eye[i] for i in range(n) if drugs[i]!='Bupropion'])
        m,s=est(z)
        printed=np.array(re.findall(r'-?\d+\.\d+',text.split('logOR')[1].split('Probabilistic')[0]),float)
        got=np.r_[m,np.c_[m-1.96*s,m+1.96*s].ravel()]
        print('forest',len(printed),np.sum(abs(got-printed)<.005),max(abs(got-printed)))
        new=np.flatnonzero((preferences(*est(pairs),1.20)==0)&(preferences(*est(pairs),1.25)!=0))
        assert len(new)==5 and all(drugs[J[k]]=='Vortioxetine' for k in new)
        cov5=pairs[new]@cov@pairs[new].T
        sd=np.sqrt(cov5.diagonal())
        cor=(cov5/np.outer(sd,sd))[np.triu_indices(5,1)]
        print('correlations',cor.min(),cor.max())
        assert len(printed)==51 and max(abs(got-printed))<.005
    print('omit',skip,'tau2',tau2)
    return est(pairs)

def preferences(m,s,swd):
    h=np.log(swd)
    return np.sign(m)*((abs(m)>h)&(abs(m)-1.96*s>-h))
runs=[fit(skip) for skip in [None,272,279]]
for h in [1.1,1.2,1.25,1.3,1.4,1.5]:
    base=preferences(*runs[0],h)
    print(h,'decided',np.count_nonzero(base))
    for run in runs[1:]:
        other=preferences(*run,h)
        changes=np.flatnonzero(base!=other)
        print(len(changes),[(drugs[I[k]],drugs[J[k]],int(base[k]),int(other[k])) for k in changes] if h==1.25 else '')

def davidson(pref):
    def fun(z):
        a,t=z[:-1],z[-1]
        mat=np.stack([a[I],a[J],t+(a[I]+a[J])/2],1)
        obs=np.choose((pref+1).astype(int),[1,2,0])
        u=logsumexp(mat,axis=1)-mat[np.arange(len(I)),obs]
        reg=sum(np.logaddexp(np.logaddexp(0,a),t+a/2)-.5*a)
        return u.sum()+reg
    opt=minimize(fun,np.zeros(n+1),method='BFGS',tol=1e-6)
    assert max(abs(opt.jac))<1e-4
    a=opt.x[:-1]
    return a-a.mean(),softmax(a)
for idx,run in enumerate(runs):
    a,pr=davidson(preferences(*run,1.25))
    if idx==0:
        table=text.split('log_ability')[-1]+doc[3].get_text().split('Forest plot')[0].replace('−','-')
        pattern=r'##\s+(\w+)\s+(-?[0-9.]+)\s+-?[0-9.]+\s+-?[0-9.]+\s+([0-9.]+)'
        target={name:(float(v),float(p)) for name,v,p in re.findall(pattern,table)}
        assert sorted(target)==drugs
        err=np.max(abs(np.array([target[t] for t in drugs])-np.c_[a,pr]),axis=0)
        print('maximum ability and probability discrepancies',err)
        assert err[0]<.0002 and err[1]<.000051
    print([(drugs[i],round(float(a[i]),4),round(float(pr[i]),4)) for i in np.argsort(-a)[:7]])
    for k in range(len(I)):
        if (drugs[I[k]],drugs[J[k]]) in [('Amitriptyline','Fluvoxamine'),('Clomipramine','Mirtazapine'),('Fluoxetine','Mirtazapine')]:
            m,s=run[0][k],run[1][k]
            print(drugs[I[k]],np.exp(abs(m)+np.array([0,-1.96,1.96])*s))
for h in [1.1,1.2,1.25,1.3,1.4,1.5]:
    a,p=davidson(preferences(*runs[0],h))
    print(h,[(drugs[i],round(float(p[i]),5)) for i in np.argsort(-a)[:3]])
m,s=runs[0]
# Each decision is active between its interval and point-estimate boundaries.
cuts=np.exp(np.r_[abs(m),1.96*s-abs(m)])
cuts=sorted(set([1.20,1.25]+[float(t) for t in cuts if 1.20<t<1.25]))
prev=preferences(m,s,1.20)
for lo,hi in zip(cuts,cuts[1:]):
    cur=preferences(m,s,(lo+hi)/2)
    if np.array_equal(prev,cur):continue
    a,p=davidson(cur)
    print(round(lo,7),[(drugs[I[k]],drugs[J[k]],int(prev[k]),int(cur[k])) for k in np.flatnonzero(prev!=cur)],drugs[a.argmax()],round(float(p[drugs.index('Vortioxetine')]),5))
    prev=cur
assert list(df.loc[df.drug_name=='Vortioxetine','studyid'])==[516]
print(df.loc[df.studyid==516].to_string(index=False))
for k in np.flatnonzero((preferences(m,s,1.20)==0)&(preferences(m,s,1.25)!=0)):
    print(drugs[I[k]],drugs[J[k]],np.exp(-m[k]+np.array([0,-1.96,1.96])*s[k]))
for h in [1.20,1.25]:
    strict=np.sign(m)*((abs(m)>np.log(h))&(abs(m)>1.96*s))
    a,p=davidson(strict)
    print('relax=False',h,drugs[a.argmax()],p[drugs.index('Vortioxetine')])
