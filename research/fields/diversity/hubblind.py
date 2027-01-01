"""Reselect the centre using only training populations in each spatial fold."""
from pathlib import Path
import sys
import numpy as np
from oahub import read, travel, arc


def folds(geo,width,offset):
    keys=np.floor(geo/width+offset)
    for k in np.unique(keys,axis=0):
        yield (keys==k).all(1)


def predict(age,geo,y,c,x,raw,test,adjust=True,weights=None):
    tr=~test
    design=np.ones((len(y),1))
    if adjust=="linear":
        design=np.column_stack([design,age])
    elif adjust=="bands":
        design=np.eye(4)[np.digitize(age,[5001,10001,20001])]
    elif adjust:
        design=np.column_stack([design,np.log1p(age/1000)])
    weight=np.ones(tr.sum()) if weights is None else weights[tr]
    def solve(z,target):
        h=np.sqrt(weight)[:,None]
        return np.linalg.lstsq(h*z[tr],h*target[tr],rcond=None)[0]
    def fit(z):
        return z@solve(z,y[:,None]).ravel()
    base=fit(design)
    plane=fit(np.column_stack([design,geo]))
    # Partial out the same baseline from all distances, using training data only.
    v=x-(design@solve(design,x.T)).T
    denom=(v[:,tr]**2)@weight
    dot=v[:,tr]@(weight*(y-base)[tr])
    gain=np.maximum(dot,0)**2/np.maximum(denom,1e-10)
    gain[raw[:,tr].min(1)>2000]=-1
    best=gain.argmax()
    assert gain[best]>0
    def radial(i):
        return base+v[i]*max(0,dot[i])/denom[i]
    fixed=arc(np.array([[28.75,52.75],[26.25,56.25],[33,36]]),c).argmin(1)
    return np.column_stack([base,plane,radial(best),*map(radial,fixed)])[test],c[best]


def evaluate(inputs,width,offset,adjust=True,balance=False):
    age,geo,y,*_=inputs
    pred=np.empty((len(y),6))
    centers=[]
    weights=sum(t/t.sum() for t in folds(geo,width,offset)) if balance else None
    for test in folds(geo,width,offset):
        pred[test],center=predict(*inputs,test,adjust,weights)
        centers.append(center)
    err=((pred-y[:,None])/y.std())**2
    return np.sqrt(err.mean(0)),np.array(centers),err


def main(root,out):
    data,_,grid=read(root)
    age,lat,lon,y,w=data[(data[:,4]>.75)&(data[:,0]>0)].T
    geo=np.column_stack([lat,lon])
    c,x,raw=travel(geo,grid,-80,5)
    inputs=age,geo,y,c,x,raw
    print('width offset adjust folds | base plane search upland Hormuz Levant | max km apart')
    scores=[]
    regional=[]
    balanced=[]
    for width in [5,10,15]:
        for off in [(0,0),(.5,0),(0,.5),(.5,.5)]:
            for adjust in [True,False]:
                rmse,centers,err=evaluate(inputs,width,off,adjust)
                print(width,off,adjust,len(centers),*('%.4f'%s for s in rmse),round(arc(centers,centers).max()))
                if adjust:
                    scores.append(rmse)
                    _,_,be=evaluate(inputs,width,off,True,True)
                    balanced.append(np.sqrt(np.mean([be[t].mean(0) for t in folds(geo,width,off)],axis=0)))
                    regional.append(np.sqrt(np.mean([err[t].mean(0) for t in folds(geo,width,off)],axis=0)))
                if width==10 and off==(0,0) and adjust:
                    standard=centers
                    print('peaks',np.unique(centers,axis=0,return_counts=True))
                    for test in folds(geo,width,off):
                        print('block',np.floor(geo[test][0]/width).astype(int)*width,test.sum(),
                              *('%.3f'%s for s in err[test].sum(0)))
    scores=np.array(scores)
    print('search wins against each', (scores[:,2,None]<scores).sum(0))
    print("equal-region in grid order",np.round(regional,4))
    print("balanced fit and scoring",np.round(balanced,4))
    print("first balanced",np.bincount(np.argmin(balanced,axis=1),minlength=6))
    print("first by region",np.bincount(np.argmin(regional,axis=1),minlength=6))
    print('sample south limit',lat.min())
    for adjust in [True,False,"linear","bands"]:
        for keep in [np.ones(len(c),bool),c[:,0]>=lat.min()]:
            filtered=raw.copy()
            filtered[~keep]=np.inf
            params=age,geo,y,c,x,filtered
            r,cc,e=evaluate(params,10,(0,0),adjust)
            per=np.sqrt(np.mean([e[t].mean(0) for t in folds(geo,10,(0,0))],axis=0))
            print('age setting, floor, southern peaks, pooled, equal-region',adjust,c[keep,0].min(),
                  sum(cc[:,0]<lat.min()),r.round(4),per.round(4))
            if keep.all() and adjust is True:
                print('distance from centres to nearest training site km',
                      np.round([arc(q[None],geo[~t]).min() for q,t in zip(cc,folds(geo,10,(0,0)))]))
    plot(scores,np.array(regional),standard,geo,out)


def plot(scores,regional,centers,geo,out):
    import matplotlib.pyplot as plt
    fig,(a,b)=plt.subplots(1,2,figsize=(10,4.2))
    loc,n=np.unique(centers,axis=0,return_counts=True)
    a.scatter(geo[:,1],geo[:,0],s=20,color='#426483',label='Ancient group')
    a.scatter(loc[:,1],loc[:,0],s=n*44,facecolors='none',edgecolors='#b04725',lw=2,label='Selected centre')
    a.axhline(geo[:,0].min(),color='#637787',ls=':',lw=1)
    a.set(title='One region withheld at a time',xlabel='Longitude (°E)',ylabel='Latitude (°N)')
    a.legend(frameon=False,fontsize=9)
    for j,label in enumerate(['Age','Age + plane','Age + search','Age + uplands','Age + Hormuz','Age + Levant']):
        x=scores[:,j]
        b.scatter(x,j-.1+np.linspace(-.07,.07,len(x)),s=18,alpha=.7,color='#426483',label='Per group' if j==0 else None)
        b.scatter(regional[:,j],j+.1+np.linspace(-.07,.07,len(x)),s=18,alpha=.7,color='#b04725',label='Per region' if j==0 else None)
    b.set_ylim(-.5,6.6)
    b.legend(loc='lower center',ncol=2,frameon=False,fontsize=9)
    b.set(yticks=range(6),yticklabels=['Age','Age + plane','Age + search','Age + uplands','Age + Hormuz','Age + Levant'],
          title='Twelve ways to divide the map',xlabel='Prediction error (SD, lower is better)')
    b.invert_yaxis()
    for ax in a,b:
        ax.spines[['top','right']].set_visible(False)
    fig.tight_layout()
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
