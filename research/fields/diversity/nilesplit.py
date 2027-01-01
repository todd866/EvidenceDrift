"""Pairwise clock consistency and an exact two-deme contact example."""
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
import pymupdf
from scipy.linalg import expm
from scipy.optimize import brentq
from nilemask import FILES

# E Egypt1 masked, W Wolayta masked, G Gumuz, Y Yoruba, C CEU.
NAMES='EWGYC'
COLUMNS={'YC':143,'YG':174,'GC':238,'EY':301,'EC':332,
         'EG':364,'WY':396,'WC':428,'WG':460}


def read(root,threshold=205):
    name,digest,_=FILES[0]
    path=root/('nile'+name)
    assert sha256(path.read_bytes()).hexdigest()==digest
    with pymupdf.open(path) as doc:
        obj,=doc[3].get_images()
        pix=pymupdf.Pixmap(doc,obj[0])
        assert (pix.height,pix.width,pix.n)==(614,1335,3)
        gray=np.frombuffer(pix.samples,dtype='u1').reshape(614,1335,3).mean(axis=2)
    result={}
    for pair,x in COLUMNS.items():
        widths=(gray[45:550,x-8:x+9]<threshold).sum(axis=1)
        ends=np.flatnonzero(widths)
        dot=np.flatnonzero(widths>=12)
        assert 6<=len(dot)<=16
        rows=45+np.array([ends[-1],dot.mean(),ends[0]])
        result[pair]=(558.5-rows)*120/506.5
    return result


def clock(obs,radius=None,ew=(0,np.inf)):
    # The largest compatible ultrametric below the upper bounds is
    # the minimum, over connecting paths, of their largest edge.
    low=np.zeros((5,5))
    high=np.full((5,5),np.inf)
    np.fill_diagonal(high,0)
    for pair,(a,b,c) in obs.items():
        i,j=map(NAMES.index,pair)
        low[i,j]=low[j,i]=a if radius is None else max(0,b-radius)
        high[i,j]=high[j,i]=c if radius is None else b+radius
    low[0,1]=low[1,0]=ew[0]
    high[0,1]=high[1,0]=ew[1]
    for k in range(5):
        high=np.minimum(high,np.maximum(high[:,k,None],high[k,None,:]))
    return high if np.all(high>=low) else None


def radius(obs,minimum):
    a,b=0.,150.
    for _ in range(45):
        x=(a+b)/2
        if clock(obs,x,(minimum,np.inf)) is None:
            a=x
        else:
            b=x
    return b


def rate(age,split,m,ne=10000):
    # Rows are starting states, columns are current states, same or
    # different deme. Missing probability mass has already coalesced.
    if age>=split:
        return 1.
    if age<=10:
        return 0.
    c=1/(2*ne)
    q=np.array([[-2*m-c,2*m],[2*m,-2*m]])
    # Survival through initial isolation cancels after row normalisation.
    p=expm(q*((min(age,25)-10)*1000/30))
    p[:,0]*=np.exp(-c*max(0,age-25)*1000/30)
    conditional=p[:,0]/p.sum(axis=1)
    return conditional[1]/conditional[0]


def thresholds(split,m):
    end=rate(25,split,m)
    return [brentq(lambda age:rate(age,split,m)-v,10,25) if end>=v else split
            for v in [.25,.5,.75]]


def main(root,out):
    import matplotlib.pyplot as plt
    raw=read(root)
    obs={p:np.rint(v) for p,v in raw.items()}
    text={p:v.copy() for p,v in obs.items()}
    text['EC'][1],text['WC'][1]=55,65
    print('pair and Figure 3 ka, approximate endpoints and dot')
    for p,v in raw.items():
        print(p,v.round(2))
    print('threshold box maximum EW',clock(obs)[0,1])
    print('threshold box zero EW witness',clock(obs,ew=(0,0)))
    for mode,c in [('dots',obs),('prose CEU',text)]:
        print(mode,'required EW minimum and least uniform shift ka')
        for age in [0,25,30,45,55,65]:
            print(age,round(radius(c,age),2))
    print('drop one reference: required adjustment, retaining observations only')
    for key in 'GYC':
        subset={p:v for p,v in obs.items() if key not in p}
        print(key,round(radius(subset,0),2),round(radius(subset,55),2))
    print('m split ka, 25/50/75 crossings, rate at 55 ka')
    for m in [0,.0003,.0006,.001,.0015,.002]:
        print('single lineage switch fraction',round(float((1-np.exp(-2*m*500))/2),4))
        for age in [30,90]:
            print(m,age,np.round(thresholds(age,m),3),round(float(rate(55,age,m)),4))
    fig,ax=plt.subplots(1,2,figsize=(10,4.4),layout='constrained')
    for i,(ref,label) in enumerate([('G','Gumuz'),('Y','Yoruba'),('C','CEU')]):
        for key,dy,color,name in [('E',.1,'#11746d','Egypt1'),('W',-.1,'#aa4920','Wolayta')]:
            a,b,c=raw[key+ref]
            ax[0].plot([a,c],[i+dy]*2,color=color)
            ax[0].scatter(b,i+dy,c=color,s=42,label=name if i==0 else None)
    ax[0].set(yticks=[0,1,2],yticklabels=['Gumuz','Yoruba','CEU'],xlabel='Thousands of years ago',
              title='Masked pairs in Figure 3',ylim=(-.4,2.4),xlim=(0,105))
    ax[0].legend(loc='lower right')
    ages=np.linspace(0,100,1001)
    for split,col,style in [(30,'#11746d','-'),(90,'#aa4920','--')]:
        ax[1].plot(ages,[rate(a,split,.0015) for a in ages],style,color=col,lw=2,label=f'Split at {split} ka')
    ax[1].axvspan(10,25,color='gray',alpha=.14,label='Contact')
    for v in [.25,.5,.75]:
        ax[1].axhline(v,color='gray',ls=':',lw=.8)
    ax[1].set(xlabel='Thousands of years ago',ylabel='Relative cross-coalescence rate',
              title='Two illustrative histories',ylim=(-.02,1.05))
    ax[1].legend(loc='lower right')
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
