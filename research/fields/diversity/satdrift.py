"""Read the embedded Figure S4B raster and compare outgroup drift differences."""
from pathlib import Path
import sys
from itertools import permutations
import pymupdf
import numpy as np
import matplotlib.pyplot as plt
from satbasal import data

# Manual label order from top to bottom. Spelling harmonized to S3.
LABELS="""Villabruna Dzudzuana2 Samara LaBrana Koros-HG Loschbour
Anatolia-Aceramic-Farmers Anatolia-HG Kotias Vestonice16 Bichon-HG Anatolia_N
Levant-N Ostuni1-HG GoyetQ116 ElMiron Satsurblia Baikal-HG Sunghir Israel_Natufian
Kostenki-14 CC7-335 Tianyuan Iran-N Maltaa ZKU002 BB7-240 F6-260 Ust_Ishim Oase1 Morocco-HG""".split()


def centers(mask):
    x=np.flatnonzero(mask)
    return [float(g.mean()) for g in np.split(x,np.where(np.diff(x)>1)[0]+1) if len(g)]


def digitize(path,black=100,color=80):
    with pymupdf.open(path) as doc:
        page=doc[6]
        assert 'Figure S4:' in page.get_text()
        img,alpha,w,h,*_=page.get_images()[0]
        assert (w,h)==(1679,1498)
        a=pymupdf.Pixmap(doc,img)
        b=pymupdf.Pixmap(doc,alpha)
        rgb=np.asarray(a.samples_mv).reshape(h,w,3).astype(int)
        opaque=np.asarray(b.samples_mv).reshape(h,w)>150
    dark=(rgb.max(2)<black)&opaque
    chroma=(np.ptp(rgb,axis=2)>color)&opaque
    x0,*_,x1=centers(dark[612:615,1270:1666].sum(0)>=2)
    result=[]
    for y in np.linspace(15.5,600.5,len(LABELS)):
        area=np.s_[round(y)-6:round(y)+7,1270:1666]
        lo,hi=centers(dark[area].sum(0)>=9)
        dot,=centers(chroma[area].sum(0)>3)
        assert abs(dot-(lo+hi)/2)<=1
        result.append((dot,(hi-lo)/2))
    return np.array(result),x0,(x1-x0)/.08


def floor_z(px,ref=1,eps=1):
    d=np.abs(px[ref,0]-px[:,0])
    return np.maximum(0,d-2*eps)/(px[:,1]+px[ref,1]+2*eps)


def main(root,chart):
    table={r[1]:r for r in data(root)}
    assert set(LABELS)-table.keys()=={'Oase1','Dzudzuana2'} and len(table)==29
    px,x0,scale=digitize(root/'sat1.pdf')
    vals=.20+(px[:,0]-x0)/scale
    se=px[:,1]/scale
    gap=vals[1]-vals
    err=se[1]+se
    z=floor_z(px)
    print('origin at .20 and pixels per unit',x0,scale)
    print('label f3 SE Dz-minus-X min-abs-Z min-with-1px S3-f4 S3-sites')
    for i,k in enumerate(LABELS):
        row=table.get(k)
        print(k,*np.round([vals[i],se[i],gap[i],abs(gap[i])/err[i],z[i]],6),
              *([float(row[2]),row[5]] if row else ['-','-']))
    for ref in [0,1]:
        for eps in [0,1,2]:
            lower=floor_z(px,ref,eps)
            print('reference, pixel tolerance, >1.96, >3',LABELS[ref],eps,
                  [k for k,v in zip(LABELS,lower) if v>1.96],[k for k,v in zip(LABELS,lower) if v>3])
    both=[i for i,k in enumerate(LABELS) if k in table]
    f4=np.array([float(table[LABELS[i]][2]) for i in both])
    print('sign disagreements',[LABELS[i] for i,v in zip(both,f4) if v*gap[i]<0])
    print('gaps beyond 1px per dot vs S3',sum(abs(gap[both]-f4)>2/scale+.0000005))
    print('correlation needed at 1.96 Villabruna vs Dzudzuana2',
          round((se[0]**2+se[1]**2-(gap[0]/1.96)**2)/(2*se[0]*se[1]),5))
    implied=np.array([[float(r[3]*r[4]),float(r[3])] for r in table.values()])
    matched=[LABELS.index(k) for k in table]
    delta=(implied[:,None,:]-np.column_stack([vals,se])[None,:,:])*scale
    print('implied f3, SD, dot error px, half-bar error px, matches within one pixel')
    for k,row,est,d in zip(table,matched,implied,delta):
        candidates=[LABELS[j] for j in np.flatnonzero(abs(d).max(axis=1)<=1)]
        print(k,*np.round(est,9),*np.round(d[row],5),candidates)
    costs=[max(abs(delta[i,j]).max() for i,j in zip(range(25,29),perm))
           for perm in permutations(matched[-4:])]
    print('best and next worst-coordinate errors',np.round(sorted(costs)[:2],5))
    fig,(a,b)=plt.subplots(1,2,figsize=(11,5.1),layout='constrained',gridspec_kw={'width_ratios':[1.25,1]})
    idx=[0,1,2,8,16,21,25,26,27,28,30]
    y=np.arange(len(idx))
    a.errorbar(vals[idx],y,xerr=se[idx],fmt='o',color='#126866',capsize=3)
    a.set(yticks=y,yticklabels=[LABELS[i] for i in idx],xlabel='Outgroup f3 with SAT29 ± one SE',
          title='Selected comparisons from Figure S4B')
    a.invert_yaxis()
    idx=matched[-4:]
    y=np.arange(4)
    for off,x,e,label,c in [(-.09,vals[idx],se[idx],'Read from figure','#126866'),
                           (.09,implied[-4:,0],implied[-4:,1],'Table Z × SD, with SD bars','#b74e20')]:
        b.errorbar(x,y+off,xerr=e,fmt='o',color=c,capsize=3,label=label)
    b.set(yticks=y,yticklabels=[LABELS[i] for i in idx],xlabel='Statistic reconstructed from each source',
          title='Four Table S3 rows reproduce the figure',ylim=(4.2,-.55))
    b.legend(frameon=False,loc='lower center')
    fig.savefig(chart,dpi=145)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
