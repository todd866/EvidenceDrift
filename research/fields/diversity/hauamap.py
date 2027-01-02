"""Match archived transects to measurements in separate, wider scans."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import sys
import tarfile
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import cKDTree
from scipy.stats import rankdata


def read(path):
    lines,maps=defaultdict(list),defaultdict(list)
    seen=set()
    with tarfile.open(path) as source:
        for m in source:
            if not m.name.endswith('.csv'):
                continue
            folder,name=m.name.split('/',1)[1].rsplit('/',1)
            raw=source.extractfile(m).read()
            key=sha256(raw).digest()
            if key in seen:
                continue
            seen.add(key)
            a=np.loadtxt(BytesIO(raw),delimiter=',')
            step=np.median(np.linalg.norm(np.diff(a[:,:2],axis=0),axis=1))
            if '_30_' in name and re.search(r'linescan\d*_analyzed_data\.csv$',name) and .025<=step<=.035:
                lines[folder].append((name,a))
            elif '_50_' in name and len(a)>600:
                maps[folder].append((name,a))
    return lines,maps


def neighbours(line,wide,dims=3):
    # Exclude exact coordinate coincidences before using any ratios.
    d,i=cKDTree(wide[:,:dims]).query(line[:,:dims],k=6)
    d[d<1e-6]=np.inf
    sel=np.argsort(d,axis=1)[:,:3]
    return np.take_along_axis(d,sel,axis=1),np.take_along_axis(i,sel,axis=1)


def match(lines,maps,dims=3):
    out=[]
    for f,group in lines.items():
        for name,line in group:
            choices=[]
            for filename,wide in maps[f]:
                d,i=neighbours(line,wide,dims)
                choices.append((np.median(d[:,2]),filename,d,i,wide))
            if choices:
                _,filename,d,i,wide=min(choices,key=lambda item:item[:2])
                out.append((f,name,filename,line,d[:,2],np.median(wide[i,5],axis=1)))
    return out


def evaluate(matches,radius):
    rows=[]
    for f,name,filename,line,d,z in matches:
        keep=d<=radius
        if keep.mean()<.8:
            continue
        x,y=line[keep,5],z[keep]
        a,b=[(rankdata(v)-.5)/len(v) for v in (x,y)]
        corr=np.corrcoef(a,b)[0,1]
        control=np.corrcoef(a,np.roll(b,len(b)//2))[0,1]
        pos=keep.cumsum()-1
        ends=[]
        for s in (slice(10),slice(-10,None)):
            mask=keep[s]
            if mask.sum()>=8:
                ends.append((np.median(a[pos[s][mask]]),np.median(b[pos[s][mask]])))
            else:
                ends.append((np.nan,np.nan))
        rows.append((f,name,filename,corr,control,*ends))
    return rows


def main(root,chart):
    lines,maps=read(root/'haua.tar.gz')
    print('lines, wide files',sum(map(len,lines.values())),sum(map(len,maps.values())))
    matches=match(lines,maps)
    print('has candidate',len(matches))
    for r in [.075,.1,.15,.2]:
        rows=evaluate(matches,r)
        pairs=np.array([v for row in rows for v in row[5:] if np.isfinite(v[0])])
        print('radius, lines, shells, median correlations direct and shifted, ends, median absolute gap, >=.25',
              r,len(rows),len(set(x[0] for x in rows)),*np.round(np.median([x[3:5] for x in rows],axis=0),4),
              len(pairs),round(np.median(abs(pairs[:,0]-pairs[:,1])),4),sum(abs(pairs[:,0]-pairs[:,1])>=.25))
        if r==.1:
            for x in rows:
                if x[0].endswith('HF_UT-2_7_O'):
                    print(x[1],x[2],np.round(x[3:5],4),np.round(x[5:],4))
    rows=evaluate(matches,.1)
    planar=evaluate(match(lines,maps,2),.1)
    print('XY only lines, first, last, median correlations',len(planar),
          *[sum(np.isfinite(x[side][0]) for x in planar) for side in [5,6]],
          np.round(np.median([x[3:5] for x in planar],axis=0),4))
    group=defaultdict(list)
    for row in rows:
        group[row[0]].append(row)
    shell=np.array([np.mean([x[3:5] for x in v],axis=0) for v in group.values()])
    print('median shell means, direct higher',np.round(np.median(shell,axis=0),4),sum(shell[:,0]>shell[:,1]))
    for side in [5,6]:
        print('end',side-5,sum(np.isfinite(x[side][0]) for x in rows))
    print('both ends',sum(np.isfinite(x[5][0]+x[6][0]) for x in rows))
    order=defaultdict(list)
    for f,name,filename,line,d,z in matches:
        good=d<=.1
        if good.mean()<.8:
            continue
        wide=dict(maps[f])[filename]
        _,i=neighbours(line,wide)
        index=np.median(i[good],axis=1)
        rho=np.corrcoef(rankdata(index),np.arange(len(index)))[0,1]
        order['corridor' if 'linescan' in filename else 'other'].append(rho)
    for label,v in sorted(order.items()):
        print('order',label,len(v),'rho >.9 / <-.9',sum(x>.9 for x in v),sum(x<-.9 for x in v))
    for side in [5,6]:
        gaps=np.array([abs(x[side][0]-x[side][1]) for x in rows])
        print('end gap',side-5,round(np.nanmedian(gaps),4),sum(gaps>=.25),'of',np.isfinite(gaps).sum())
    blocks=[]
    fig,axes=plt.subplots(2,1,figsize=(9,5.4),layout='constrained',sharey=True)
    for f,name,filename,line,d,z in matches:
        good=d<=.1
        if good.mean()>=.8:
            block=np.array([[np.median(line[idx,5]),np.median(z[idx])] for idx in np.array_split(np.flatnonzero(good),20)])
            x,y=rankdata(block,axis=0).T
            blocks.append([np.corrcoef(x,y)[0,1],np.corrcoef(x,np.roll(y,10))[0,1]])
        if f.endswith('HF_UT-2_7_O'):
            ax=axes[int('linescan2' in name)]
            ax.plot(line[:,5],color='#2a607e',lw=1,label='Line')
            ax.plot(np.where(good,z,np.nan),color='#cd6926',lw=1,label='Nearby map median')
            ax.set(yscale='log',ylabel='Exported ratio',title='Specimen O, '+('second' if 'linescan2' in name else 'first')+' line file')
            for sl in [slice(10),slice(-10,None)]:
                ok=good[sl]
                if ok.sum()>=8:
                    print('end raw ratios',np.round([np.median(line[sl,5][ok]),np.median(z[sl][ok])],5))
            print(name,len(line),'coverage',np.round([(d<=v).mean() for v in [.075,.1,.15,.2]],4),
                  'first last',np.round([np.median(d[:10]),np.median(d[-10:])],4))


    print('20 block medians, rank correlations',np.round(np.median(blocks,axis=0),4))
    axes[0].legend(frameon=False,ncol=2)
    axes[1].set_xlabel('Reading in file order')
    fig.savefig(chart,dpi=145)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
