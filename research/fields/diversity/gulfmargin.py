"""Cross-check the earlier ancestry surface against connected marine water."""
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
import rasterio
from oahub import read,travel,corr

TILE='ETOPO_2022_v1_15s_N30E045_surface.tif'


def inputs(root):
    for name,digest in [(TILE,'fb6d1f74de28511f1d255930e06c50c87aa6056a2969c68cdfeccfe972a1acaf'),
                        ('spratt2016.txt','4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c')]:
        assert sha256((root/name).read_bytes()).hexdigest()==digest
    with rasterio.open(root/TILE) as ds:
        assert ds.bounds==(45,15,60,30) and ds.shape==(3600,3600)
        z=ds.read(1)[:2160,480:]
        assert z.min()>-10000
    levels={}
    for line in (root/'spratt2016.txt').read_text().splitlines():
        fields=line.split()
        if fields and fields[0].isdigit() and 45<=int(fields[0])<=70:
            levels[int(fields[0])]=tuple(float(fields[i]) for i in [3,1,4,5])
    assert len(levels)==26
    return z,levels


def ocean(z,h,seed,diag=False):
    a,_=ndi.label(z<=h,ndi.generate_binary_structure(2,2 if diag else 1))
    assert a[seed]!=0
    return a==a[seed]


def sphere(p):
    y,x=np.radians(p).T
    return np.column_stack([np.cos(y)*np.cos(x),np.cos(y)*np.sin(x),np.sin(y)])


def at(p,res):
    return ((30-p[:,0])*res).astype(int),((p[:,1]-47)*res).astype(int)


def coast(z,h,p,res=240,diag=False):
    wet=ocean(z,h,(6*res,12*res),diag)
    rim=wet & ~ndi.binary_erosion(wet,border_value=1)
    i,j=np.where(rim)
    edges=np.column_stack([30-(i+.5)/res,47+(j+.5)/res])
    chord,_=cKDTree(sphere(edges)).query(sphere(p))
    km=12742*np.arcsin(chord/2)
    km[wet[at(p,res)]]=0
    return km,wet


def scores(root):
    data,_,grid=read(root)
    a=data[data[:,4]>.75]
    c,x,raw=travel(a[:,1:3],grid,-80,5)
    valid=raw.min(1)<=2000
    r=corr(x,a[:,3])
    top=c[valid][np.argmax(r[valid])]
    print('full peak',*top,'r %.5f'%max(r[valid]))
    m=valid&(c[:,0]>=23)&(c[:,0]<30)&(c[:,1]>=48)&(c[:,1]<59)
    blocks=np.floor(a[:,1]/10)*100+np.floor(a[:,2]/10)
    rows=[]
    for b in np.unique(blocks):
        keep=blocks!=b
        assert np.all(raw[m][:,keep].min(1)<=2000)
        rows.append(corr(x[m][:,keep],a[keep,3]))
    return c[m],r[m],np.array(rows)


def compare(rows,dist,dry):
    near=dry & (dist<=30)
    far=dry & (dist>=200)
    return rows[:,far].max(1)-rows[:,near].max(1)


def plot(z,c,r,peak,levels,results,path):
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap
    fig=plt.figure(figsize=(12,8),facecolor='#faf9f5')
    fig.text(.07,.93,'A genetic peak in the hills, a close fit by the water',fontsize=20,weight='bold',color='#164359')
    fig.text(.07,.885,'The same ancestry surface under two sea levels  /  Gulf basin and Strait of Hormuz',fontsize=13)
    for i,t in enumerate([60,50]):
        ax=fig.add_axes([.07+i*.47,.45,.421,.38])
        h=levels[t][1]
        d,wet=coast(z,h,c)
        dry=z[at(c,240)]>h
        near=dry&(d<=30)
        choices=[peak,np.flatnonzero(near)[r[near].argmax()]]
        mask=np.select([wet,z<=0,z<500,z<1500],[0,1,2,3],default=4)
        ax.imshow(mask,extent=(47,60,21,30),cmap=ListedColormap(['#286b89','#efcb83','#efe9da','#c6c6ab','#a8b19a']),
                  interpolation='nearest',vmin=0,vmax=4,aspect=1.12)
        for j,k in enumerate(choices):
            y,x=c[k]
            ax.scatter(x,y,marker=['*','o'][j],s=[180,76][j],color=['#672359','#d44824'][j],
                       edgecolor='white',linewidth=1,zorder=3)
            ax.text(x-.25,y+.36,'r = %.4f'%r[k],fontsize=10,color='#162734',ha='center',
                    bbox=dict(facecolor='white',alpha=.9,edgecolor='none',pad=1.2))
        ax.scatter(56.25,26.25,marker='D',s=49,facecolor='#131c2b',edgecolor='white',linewidth=1,zorder=4)
        ax.set_title(f'{t},000 years ago   /   {h:.1f} m   /   peak {d[peak]:.0f} km from sea',loc='left',size=11)
        ax.tick_params(length=0,labelsize=9)
        ax.set_xticks([48,51,54,57,60])
        ax.set_yticks([22,24,26,28,30])
        for s in ax.spines.values():
            s.set_visible(False)
    fig.text(.07,.394,'Blue is connected sea. Gold is low ground outside it. Star = peak. Circle = best near sea at date. Diamond = fixed candidate.',size=10)
    ax=fig.add_axes([.08,.14,.87,.20])
    dates=sorted(results,reverse=True)
    values=np.array([[row[0] for row in results[t]] for t in dates])
    ax.fill_between(dates,values[:,1],values[:,2],color='#dfebef')
    ax.plot(dates,values[:,0],color='#17425a',label='Seven-record estimate',lw=2)
    ax.plot(dates,values[:,3],color='#b34321',label='Alternative longer series',lw=1.8,ls='--')
    ax.set_xlim(70,45)
    ax.set_ylabel('Peak to sea (km)')
    ax.set_xlabel('Thousands of years before present')
    ax.legend(loc='upper right',frameon=False)
    ax.spines[['top','right']].set_visible(False)
    fig.text(.07,.025,'Shading uses published global sea-level limits on fixed modern relief. Distances are illustrative. No settlement is identified.',size=10)
    fig.savefig(path,dpi=120)
    plt.close(fig)


def local(z,point,low,high):
    # Test the full half-degree box around the selected candidate.
    for q in [1,4,20]:
        zz=z if q==1 else z.reshape(2160//q,q,3120//q,q).mean((1,3))
        res=240//q
        i,j=(int(v[0]) for v in at(point,res))
        labels,_=ndi.label(zz>high)
        mainland=labels[6*res,6*res]  # 24 N, 53 E
        assert mainland>0
        sl=np.s_[i-res//4:i+res//4,j-res//4:j+res//4]
        p,w=coast(zz,low,point,res)
        near=ndi.distance_transform_edt(~w,sampling=(111.195/res,99.73/res))[sl]
        robust=(labels[sl]==mainland)&(near<=30)
        print('local divisor',q,'point connected',bool(labels[i,j]==mainland),
              'km %.2f'%p[0],'mainland within 30 km',int(robust.sum()),robust.size)


def report(root,target):
    z,levels=inputs(root)
    c,r,rows=scores(root)
    peak=r.argmax()
    print('Gulf cells',len(c),'peak elevation %.1f'%z[at(c,240)][peak])
    print('central sea m | peak to sea km | near count and r | distant count and r | best near lat lon')
    zones=[]
    def compute(h,main=False):
        d,_=coast(z,h,c)
        dry=z[at(c,240)]>h
        near=dry&(d<=30)
        far=dry&(d>=200)
        if main:
            zones.append((dry,d,compare(rows,d,dry)))
        return (d[peak],near.sum(),max(r[near]),far.sum(),max(r[far]),*c[near][r[near].argmax()])
    results={}
    for t,hs in sorted(levels.items(),reverse=True):
        row=compute(hs[1],True)
        results[t]=[row]
        print(t,'%.2f'%hs[1],'%.1f %d %.5f %d %.5f %.2f %.2f'%row)
    for k in [0,2,3]:
        for t,hs in levels.items():
            results[t].append(compute(hs[k]))
    for k,label in enumerate(['central','lower','upper','long']):
        a=np.array([v[k] for v in results.values()])
        gap=a[:,4]-a[:,2]
        print(label,'peak km %.1f..%.1f, far minus near %.5f..%.5f, near within .02 %d'%(
              min(a[:,0]),max(a[:,0]),min(gap),max(gap),sum(r[peak]-a[:,2]<=.02)))
    plot(z,c,r,peak,levels,results,target)
    deltas=np.array([v[2] for v in zones])
    print('block deletions',len(rows),'far minus near %.5f..%.5f'%(deltas.min(),deltas.max()),
          'near leads per age',int((deltas<0).sum(1).min()),int((deltas<0).sum(1).max()))
    fixed=np.all([dry for dry,d,_ in zones],axis=0)
    worst=np.max([d for dry,d,_ in zones],axis=0)
    print('always dry',sum(fixed),'minimum worst distance %.1f'%min(worst[fixed]))
    for limit in [15,30,50,100]:
        keep=fixed&(worst<=limit)
        print('always near',limit,sum(keep),round(float(r[keep].max()),5) if keep.any() else '-')
    low=min(hs[0] for hs in levels.values())
    high=max(hs[2] for hs in levels.values())
    extreme=coast(z,low,c)[0]
    for mask,dist in [(fixed,worst),(z[at(c,240)]>high,extreme)]:
        ok=mask & (dist<=30)
        best=np.flatnonzero(ok)[r[ok].argmax()]
        print('persistent 30 km',sum(ok),'best',*c[best],'worst %.2f elevation %.1f r %.5f'%(dist[best],z[at(c,240)][best],r[best]))
    print('extremes',low,high)
    local(z,c[[best]],low,high)
    for h in [0,-50,-65,-75,-80,-85,-100]:
        print('level',h,'km peak and westmost connected longitude')
        for q,diag in [(1,False),(1,True),(4,False),(20,False)]:
            zz=z if q==1 else z.reshape(2160//q,q,3120//q,q).mean((1,3))
            km,wet=coast(zz,h,c,240//q,diag)
            west=np.where(wet[:7*(240//q)].any(0))[0][0]
            print(q,diag,'%.1f %.2f'%(km[peak],47+(west+.5)*q/240))


if __name__=='__main__':
    report(Path(sys.argv[1]),sys.argv[2])
