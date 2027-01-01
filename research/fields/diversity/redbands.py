"""Cross-shore contrast on both Red Sea margins, 13–27 N."""
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
import rasterio
from tihama import component, inputs, STEP

LAT = np.arange(13,27)
WIDTH = (2,5,10,20)
SIDES = ('Africa','Arabia')


def cell(lat,lon):
    return int((27.25-lat)*240),int((lon-30)*240)


def relief(root):
    _,levels=inputs(root)  # checks the two tiles and sea-level file
    parts=[]
    for n,start,end in [(30,660,3600),(15,0,540)]:
        with rasterio.open(root/f'ETOPO_2022_v1_15s_N{n}E030_surface.tif') as ds:
            parts.append(ds.read(1,window=((start,end),(0,3600))))
    z=np.vstack(parts)
    assert z.shape==(3480,3600) and z.min()>-10000
    return z,levels[55]


def coast(z,level,diag=False):
    wet=component(z<level,cell(15,42),diag)
    assert not wet[:, :60].any() and not wet[:, -60:].any()
    west=component(~wet,cell(20,33))
    east=component(~wet,cell(20,44))
    assert not (west & east).any()
    return wet,west,east


def measures(z,level,modern,diag=False):
    wet,*land=coast(z,level,diag)
    assert not (wet & ~modern[0]).any()
    # Sum total land, dry today, still joined to the same mainland.
    result=np.zeros((len(LAT),2,len(WIDTH),3))
    for j,lat in enumerate(LAT):
        start=cell(lat+1,30)[0]
        rows=slice(start,start+240)
        padded=slice(start-60,start+300)
        dx=STEP*np.cos(np.radians(lat+.5))
        dist=ndi.distance_transform_edt(~wet[padded],sampling=(STEP,dx))[60:-60]
        area=STEP**2*np.cos(np.radians(lat+1-(np.arange(240)+.5)/240))
        for s,mask in enumerate(land):
            i,k=np.where(mask[rows] & (dist<=max(WIDTH)))
            bins=np.searchsorted(WIDTH,dist[i,k])
            assert len(i)>0
            for m,weight in enumerate([area[i],area[i]*(~modern[0][rows][i,k]),
                                       area[i]*modern[s+1][rows][i,k]]):
                result[j,s,:,m]=np.bincount(bins,weight,minlength=len(WIDTH)).cumsum()
    return result


def fractions(a):
    return 100*a[...,1:]/a[...,0,None]


def report(a):
    for label,sl in [('13–27',slice(None)),('13–18',slice(5)),('18–27',slice(5,None))]:
        for side,values in zip(SIDES,a[sl].sum(axis=0)):
            print(label,side,' '.join(f'{x:.2f}/{y:.2f}' for x,y in fractions(values)))


def main(root,out):
    import matplotlib.pyplot as plt
    z,levels=relief(root)
    modern=coast(z,0)
    print('55 ka. % dry / % mainland for widths',WIDTH,'km')
    runs=[]
    for level,diag in [(v,False) for v in levels]+[(levels[1],True)]:
        print('level',level,'diagonal water',diag)
        a=measures(z,level,coast(z,0,True) if diag else modern,diag)
        runs.append(a)
        report(a)
    for threshold in [-2,2]:
        print("modern threshold m",threshold)
        report(measures(z,levels[1],coast(z,threshold)))
    a=runs[1][:,:,2,:]
    for s,side in enumerate(SIDES):
        south,north=[a[part,s].sum(axis=0) for part in [LAT<18,LAT>=18]]
        print(side,'south total, dry, mainland',south.round(2),'north',north.round(2))
        factor=fractions(north)[0]/fractions(south)[0]
        print('exposure ratio',round(float(factor),3))
        for share in [.5,.8,.9]:
            print('southern share original / exposed',share,round(float(share/(share+(1-share)*factor)),3))
    print('south latitude, then area, dry, mainland km2 and % dry by side')
    for lat,row in zip(LAT,a):
        print(lat,*[' '.join(f'{x:.2f}' for x in [*v,fractions(v)[0]]) for v in row])
    for split in [16,17,18,19,20]:
        for s,side in enumerate(SIDES):
            ranges=np.array([[fractions(r[part,s,2].sum(axis=0))[0] for part in [LAT<split,LAT>=split]] for r in runs])
            print(split,side,"south max, north min",round(float(ranges[:,0].max()),2),round(float(ranges[:,1].min()),2))
    f=fractions(np.stack(runs)[:,:,:,2,:])
    print('bands favouring Africa',np.sum(f[:,:,0,0]>f[:,:,1,0],axis=1))
    fig,axes=plt.subplots(1,2,figsize=(8,5.6),sharey=True,layout='constrained')
    for s,ax in enumerate(axes):
        vals=f[1,:,s]
        ax.barh(LAT,vals[:,0],color='#e6ac58',label='Island today')
        ax.barh(LAT,vals[:,1],color='#236662',label='Mainland today')
        ax.hlines(LAT,f[:4,:,s,0].min(axis=0),f[:4,:,s,0].max(axis=0),
                  color='black',lw=1.5,label='Dry range over four levels')
        ax.scatter(vals[:,0],LAT,c='black',s=12,zorder=3)
        ax.set(title=SIDES[s],xlim=(0,100),xlabel='Ancient strip above water today (%)')
        ax.set_yticks(LAT,[f'{j}–{j+1}°N' for j in LAT])
        ax.spines[['right','top']].set_visible(False)
    fig.suptitle('Within 10 km of the Red Sea 55,000 years ago')
    axes[1].legend(loc='lower right',fontsize=8)
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
