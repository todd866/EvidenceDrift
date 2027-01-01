"""Distance to marine water and survival of the Arabian coastal strip."""
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
import rasterio
from surdud import T, bracket, DATA

SITE = (15+11.371/60, 43+25.670/60)
STEP = 111.195/240
HASH = ['deaa83101bcc301484382fbc350a444df5757674b9fd814635c10beaa5167a6b',
        '100faf017c91e699173519dbbda30fccb1f82941eace98ddaca3f085e2697455',
        '4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c']


def inputs(root):
    paths = [root/f'ETOPO_2022_v1_15s_N{n}E030_surface.tif' for n in [30,15]]
    paths.append(root/'spratt2016.txt')
    for path, digest in zip(paths,HASH):
        assert sha256(path.read_bytes()).hexdigest()==digest
    parts=[]
    for path, north in zip(paths,[30,15]):
        with rasterio.open(path) as ds:
            assert ds.bounds==(30,north-15,45,north) and ds.shape==(3600,3600)
            parts.append(ds.read(1,window=((3120,3600) if north==30 else (0,480),(2400,3600))))
    z=np.vstack(parts)
    assert z.shape==(960,1200) and z.min()>-10000
    levels={}
    for line in paths[-1].read_text().splitlines():
        v=line.split()
        if v and v[0].isdigit() and 45<=int(v[0])<=65:
            levels[int(v[0])]=[float(v[i]) for i in [3,1,4,5]]
    assert sorted(levels)==list(range(45,66))
    return z,levels


def component(mask,seed,diagonal=False):
    labels,_=ndi.label(mask,ndi.generate_binary_structure(2,2 if diagonal else 1))
    assert labels[seed]
    return labels==labels[seed]


def cell(lat,lon):
    return int((17-lat)*240),int((lon-40)*240)


def geometry(z):
    y,x=np.ogrid[:z.shape[0],:z.shape[1]]
    lat=np.radians(17-(y+.5)/240)
    lon=np.radians(40+(x+.5)/240)
    a,b=np.radians(SITE)
    h=np.sin((lat-a)/2)**2+np.cos(a)*np.cos(lat)*np.sin((lon-b)/2)**2
    return 12742*np.arcsin(np.sqrt(h)),np.cos(lat)*STEP**2


def sea(z,level,diag=False):
    return component(z<level,cell(15,42),diag)


def strip(z,wet,now,d,area,width,radius):
    land=component(~wet,cell(*SITE))
    dist=ndi.distance_transform_edt(~wet,sampling=(STEP,STEP*np.cos(np.radians(15))))
    band=land & (d<=radius) & (dist<=width)
    total=(band*area).sum()
    return total,(band*now*area).sum()/total,band


def main(root,out):
    import matplotlib.pyplot as plt
    z,levels=inputs(root)
    d,area=geometry(z)
    now=sea(z,0)
    print('site grid elevation m',int(z[cell(*SITE)]))
    print('threshold m, nearest km, mainland strip km2, submerged %')
    fig,ax=plt.subplots(1,2,figsize=(10,4.6),layout='constrained')
    for level in [0,-30,-50,*levels[55],-110]:
        wet=sea(z,level)
        total,f,band=strip(z,wet,now,d,area,10,160)
        print(f'{level:.2f} {d[wet].min():.2f} {total:.1f} {100*f:.2f}')
        if level==levels[55][1]:
            for width,radius in [(5,160),(20,160),(10,130),(10,180)]:
                t,g,_=strip(z,wet,now,d,area,width,radius)
                print(f'  width {width} radius {radius} km: {t:.1f} km2 {100*g:.2f}%')
            print('8-neighbour distance km',round(float(d[sea(z,level,True)].min()),2))
            row=cell(*SITE)[0]
            print('same latitude km',round(float(d[row,wet[row]].min()),2))
            near=ndi.distance_transform_edt(~wet,sampling=(STEP,STEP*np.cos(np.radians(15))))
            for name,m in [('all',~wet),('diagonal',component(~wet,cell(*SITE),True)),
                           ('open water',component(~wet,cell(*SITE)))]:
                if name=='open water':
                    broad=ndi.binary_erosion(wet,iterations=5)
                    near=ndi.distance_transform_edt(~broad,sampling=(STEP,STEP*np.cos(np.radians(15))))
                    print('broad sea centre km',round(float(d[broad].min()),2))
                b=m & (d<=160) & (near<=10)
                print(f'  {name} {(b*area).sum():.1f} km2 {100*(b*now*area).sum()/(b*area).sum():.2f}%')
            near=ndi.distance_transform_edt(~wet,sampling=(STEP,STEP*np.cos(np.radians(15))))
            for low,high in [(0,10),(10,20),(20,40),(40,60)]:
                b=component(~wet,cell(*SITE)) & (d<=160) & (near>=low) & (near<high)
                print(f'  shore {low}-{high} km {(b*area).sum():.1f} km2 {100*(b*now*area).sum()/(b*area).sum():.2f}%')
            from matplotlib.colors import ListedColormap
            ax[0].imshow(np.select([wet,band,now],[3,2,1],0),extent=(40,45,13,17),
                         cmap=ListedColormap(['#f4ebd6','#bbdfcb','#da6428','#234965']),
                         interpolation='nearest',aspect=1.035)
            i,j=np.unravel_index(np.argmin(np.where(wet,d,np.inf)),d.shape)
            k=np.argmin(np.where(wet[row],d[row],np.inf))
            for u,v,lab in [(i,j,'100 km'),(row,k,'122 km')]:
                x,y=40+(v+.5)/240,17-(u+.5)/240
                print(lab,'marine cell',round(float(y),3),round(float(x),3))
                ax[0].plot([SITE[1],x],[SITE[0],y],color='black',lw=1,ls='--')
                ax[0].text((SITE[1]+x)/2,(SITE[0]+y)/2+(.05 if u==row else -.13),lab,ha='center')
            ax[0].plot(SITE[1],SITE[0],'ko')
            ax[0].text(SITE[1]+.06,SITE[0],'SD1',va='center')
            ax[0].set(xlim=(41.4,44),ylim=(14,16.4),xlabel='Longitude °E',ylabel='Latitude °N',
                      title='55 ka   •   10 km shore strip in orange')
            ax[0].text(41.47,15.95,'Red Sea',color='white')
            ax[0].contour(40+(np.arange(1200)+.5)/240,17-(np.arange(960)+.5)/240,
                          now,levels=[.5],colors='black',linewidths=.55)
    p=bracket(DATA['10'][-2:],DATA['11'][-2:])
    ages=np.array(sorted(levels))
    weights=np.array([p[(T>=a-.5)&(T<a+.5)].sum() for a in ages])
    print(f'age mass retained {weights.sum():.5f}')
    print('ka  low-level  short  high-level  long (km)')
    rows=[]
    for a in ages:
        row=[d[sea(z,l)].min() for l in levels[a]]
        print(a,*[f'{x:.2f}' for x in row])
        rows.append(row)
    r=np.array(rows)
    print('age-weighted km',np.average(r,axis=0,weights=weights).round(2))
    ax[1].fill_between(ages,r[:,0],r[:,2],color='#bbdfcb',label='Short stack limits')
    ax[1].plot(ages,r[:,1],color='#234965',label='Short stack')
    ax[1].plot(ages,r[:,3],'--',color='#b24714',label='Long stack')
    ax[1].axhline(120,color='black',ls=':',label='Published ~120 km')
    ax[1].set(xlabel='Thousands of years ago',ylabel='Nearest marine cell (km)',
              title='Straight line from SD1',xticks=ages[::4])
    ax[1].legend(loc='best',fontsize=8)
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
