"""Audit geographic coverage and a hypothetical reference subtraction."""
from pathlib import Path
import sys
import openpyxl
import numpy as np
from oahub import read,travel,arc,corr
from hubpower import SITES
from hubproxy import WEST,proxy,solve
from hubbasal import shares

EXTRA=['BedouinA','BedouinB','Jordanian','Palestinian','Yemenite_Jew']


def adjust(obs,m,ref):
    if np.any((m<0)|(m>=1)):
        raise ValueError('invalid fraction')
    return (obs-m[:,None]*ref)/(1-m[:,None])


def load(root):
    data,_,grid=read(root)
    book=openpyxl.load_workbook(root/'hub.xlsx',read_only=True,data_only=True)
    def tab(i):
        return list(book['Supplementary Data '+str(i)].values)[3:]
    geo={r[4]:r[1:4] for r in tab(2)}
    das={r[0]:np.array(r[1:]) for r in tab(3)}
    z={r[2]:r[5] for r in tab(10)}
    modern=tab(4)
    t=tab(11)
    book.close()
    names=[r[0] for r in t]+EXTRA
    assert len(set(names))==116
    points=np.array([geo[n] for n in names])
    np.testing.assert_allclose(points[:-5],data[:,:3])
    means={k:np.mean([r[2:] for r in modern if r[1]==k],axis=0)
           for k,(age,*_) in geo.items() if not age}
    print('age status, total, south, Table 11, south, strict, south')
    limit=data[(data[:,4]>.75)&(data[:,0]>0),1].min()
    for ancient in [True,False]:
        counts=[]
        for panel in [geo,names[:-5],[k for k,*_,w in t if w>.75]]:
            yy=[geo[k][1] for k in panel if (geo[k][0]>0)==ancient]
            counts.extend([len(yy),sum(y<limit for y in yy)])
        print(ancient,*counts)
    print('south boundary',limit,'southern Table 11 longitude range',
          data[data[:,1]<limit,2].min(),data[data[:,1]<limit,2].max())
    print('C6 peak',max(means,key=lambda k:means[k][5]))
    print('max retained C6',max(means[k][5] for k in names[:-5] if k in means))
    obs=np.array([das[n] for n in names])
    ref=das['Gumuz']
    nat=names.index('Natufian_EpiP')
    b=t[nat][1]
    baseline=(obs[nat,2]-b*ref[2])/(1-b)
    west=np.mean([das[r][1] for r in WEST])
    p=proxy(np.array([z.get(n,0.) for n in names]),3)
    east=das['Onge']+p[:,None]*(das['Han']-das['Onge'])
    def recover(v):
        basal=shares(v[:,2],baseline,ref[2])
        w,k=solve(v[:,:2],basal,ref[:2],west,east[:,:2])
        return np.array([basal,w,k])
    values=recover(obs)
    np.testing.assert_allclose(values[:,:-5],np.array(t,dtype=object)[:,[1,4,2]].astype(float).T,atol=1e-10,rtol=0)
    m=np.array([0.]*(len(t))+[means[k][5] for k in EXTRA])
    models={'raw':values}
    for key in ['Gumuz','Yoruba','Mbuti']:
        models[key]=recover(adjust(obs,m,das[key]))
    return points,grid,m,models


def tie(x,y):
    # The last outcome varies. Both distances use the same outcome denominator.
    z=(x-x.mean(1,keepdims=True))/x.std(1,keepdims=True)
    diff=z[0]-z[1]
    return -(diff[:-1]@y[:-1])/diff[-1]


def main(root,out):
    points,grid,m,models=load(root)
    print('C6 and estimates (basal WEC KB), order',list(models))
    for j,key in enumerate(EXTRA,-5):
        print(key,round(m[j],5),*[v[:,j].round(6) for v in models.values()])
    c,x,raw=travel(points[:,1:3],grid,-80,5)
    idx=arc(SITES,c).argmin(1)
    print('scenario n | upland Hormuz Levant | top lat lon r')
    def score(key,keep,k):
        r=corr(x[:,keep],k[keep])
        r[raw[:,keep].min(1)>2000]=-np.inf
        i=r.argmax()
        print(key,keep.sum(),*r[idx].round(5),*c[i],round(r[i],5))
        return r[idx]

    for key,(b,w,k) in models.items():
        for cutoff in [.05,.08,.10,.12]:
            keep=(w>.75)&(m<=cutoff)
            score(f'{key} {cutoff}',keep,k)
    b,w,k=models['raw']
    for cutoff in [.75,.70,.65,.60,.55,.50]:
        keep=(w>cutoff)&(m==0)
        score(f'ancient {cutoff}',keep&(points[:,0]>0),k)
        score(f'combined {cutoff}',keep,k)
        score(f'combined north {cutoff}',keep&(points[:,1]>=30.415278),k)
    strict=(m==0)&(w>.75)
    enlarged=strict|((m>0)&(m<=.08))
    old=raw[:,strict].min(1)<=2000
    new=raw[:,enlarged].min(1)<=2000
    maps=[]
    for mask in [strict,enlarged,*[strict|(np.arange(len(m))==j) for j in np.flatnonzero(enlarged&~strict)]]:
        r=corr(x[:,mask],k[mask])
        maps.append(r)
        for allowed in [old,new]:
            i=np.argmax(np.where(allowed,r,-np.inf))
            print('fixed eligibility',mask.sum(),allowed.sum(),*c[i],round(r[i],7),
                  'gap from upland',round(r[i]-r[idx[0]],7),'within .001',sum(allowed&(r>=r[i]-.001)))
    a,b=[np.argmax(np.where(ok,r,-np.inf)) for ok,r in zip([old,new],maps)]
    print('shift km, new peak km from strict panel',arc(c[[a]],c[[b]])[0,0],raw[b,strict].min())
    print('upland and alternative r',np.array(maps)[:,[a,b]])
    for mask in [strict|(np.arange(len(m))==len(m)-1),enlarged]:
        v=tie(x[[a,b]][:,mask],k[mask])
        print('two-point KB tie',mask.sum(),round(v,8),'change',round(v-k[-1],8),
              'strict SD',round(k[strict].std(),8))
        for delta in [-.002,-.001,0,.001,.002]:
            y=k[mask].copy()
            y[-1]+=delta
            r=corr(x[:,mask],y)
            i=np.argmax(np.where(old,r,-np.inf))
            print('perturb',delta,*c[i],round(r[b]-r[a],7))
    plot(c,maps,[old,new],out)


def plot(c,maps,allowed,out):
    import matplotlib.pyplot as plt
    fig,axes=plt.subplots(1,2,figsize=(10,4.3),sharey=True,layout='constrained')
    for ax,r,ok,label in zip(axes,maps,allowed,['81 groups','84 groups including three modern additions']):
        i=np.argmax(np.where(ok,r,-np.inf))
        ax.scatter(c[~ok,1],c[~ok,0],s=5,marker='s',color='#e8e8e8')
        sc=ax.scatter(c[ok,1],c[ok,0],c=r[i]-r[ok],s=5,marker='s',cmap='viridis_r',vmin=0,vmax=.025)
        ax.scatter(*c[i,::-1],s=110,marker='*',color='#cc4020',edgecolor='white',linewidth=.6)
        ax.set(title=label,xlabel='Longitude (°E)',aspect=1.1)
    axes[0].set_ylabel('Latitude (°N)')
    fig.colorbar(sc,ax=axes,label='Correlation below peak',shrink=.65,extend='max')
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
