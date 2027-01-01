"""Audit the shared contrasts from Bacho Kiro Tables S5.12–15."""
from pathlib import Path
from hashlib import sha256
from statistics import NormalDist
from itertools import combinations
import re
import sys
import pymupdf
import numpy as np


def read(root):
    path=root/'bk.pdf'
    assert sha256(path.read_bytes()).hexdigest()=='3ab7cc0555b1214ee92c53dc135dadcecf7c11c78aa5bb7cb6e909a3d0c4d0ce'
    matrices=[]
    with pymupdf.open(path) as doc:
        for i in range(57,61):
            text=doc[i].get_text()
            assert f'Table S5.{i-45} ' in text
            tokens=re.sub(r'-\s+(?=\d)','-',text.split('X/Y')[1]).split()
            assert tokens[728:]==(['1064'] if i==60 else [])
            names=tokens[:26]
            rows=np.array(tokens[26:728]).reshape(26,27)
            assert list(rows[:,0])==names and len(set(names))==26
            z=np.array([[float(v) if v!='NA' else np.nan for v in r[1:]] for r in rows])
            assert np.array_equal(np.isnan(z),np.eye(26,dtype=bool))
            np.testing.assert_allclose(z,-z.T,atol=.011,rtol=0)
            use=[j for j,n in enumerate(names) if not n.startswith('BachoKiro')]
            labels=[names[j] for j in use]
            if matrices:
                assert labels==common
            common=labels
            matrices.append(z[np.ix_(use,use)])
    assert len(common)==23
    return common,np.array(matrices)


def reversals(z,cut):
    return (np.min(z[:3],axis=0)>=cut)&(z[3]<=-cut)


def direct(root,names):
    # First three pages compare each early target against the later one.
    # Last page repeats the contrast in reverse. Column names define Y.
    forward=[]
    with pymupdf.open(root/'bk.pdf') as doc:
        for i in range(53,57):
            text=doc[i].get_text()
            assert f'Table S5.{i-45} ' in text
            t=re.sub(r'-\s+(?=\d)','-',text.split('X/Y')[1])
            for broken,fixed in [('BB7\n_','BB7_'),('CC7\n_','CC7_'),('BK_\n1653','BK1653'),
                                 ('F6_6\n20','F6_620'),('BK_1653','BK1653'),('Yana_old2','Yana_old')]:
                t=t.replace(broken,fixed)
            tokens=t.split()
            assert len(tokens)==728
            columns=tokens[:26]
            keep=[columns.index(n) for n in names]
            rows=np.array(tokens[26:]).reshape(26,27)
            def row(k):
                return rows[list(rows[:,0]).index(k),1:][keep].astype(float)
            if i<56:
                forward.append(row('BachoKiro_BK1653'))
            else:
                reverse=[row(k) for k in columns[:3]]
    np.testing.assert_allclose(forward,-np.array(reverse),rtol=0,atol=.011)
    return np.array(forward)


def main(root,out):
    names,z=read(root)
    x=direct(root,names)
    ty=names.index('Tianyuan')
    ko=names.index('Kostenki14')
    print('name | early minus later min max | Tianyuan vs name early min max then later')
    for j,k in enumerate(names):
        q=z[:,ty,j]
        print(k,x[:,j].min(),x[:,j].max(),*([q[:3].min(),q[:3].max(),q[3]] if j!=ty else ['self']))
    print('Tianyuan vs Kostenki',z[:,ty,ko])
    print('direct Tianyuan',x[:,ty],'Kostenki',x[:,ko])
    # Simultaneous two-sided normal intervals for all reported directions.
    family=4*len(list(combinations(names,2)))+x.size
    critical=NormalDist().inv_cdf(1-.05/(2*family))
    print('family and cutoff',family,round(critical,6))
    for cut in [1.96,3,critical+.005]:
        i,j=np.where(reversals(z,cut))
        print('threshold',round(cut,6),'reversals',len(i),'without LBK',sum('LBK' not in (names[a],names[b]) for a,b in zip(i,j)))
        print('reference pairs',' '.join(names[a]+'/'+names[b] for a,b in zip(i,j)))
        for sign in [1,-1]:
            print('direct',sign,*[n for n,v in zip(names,x.T) if min(v*sign)>=cut])
    chart(names,z,x,out)


def chart(names,z,x,out):
    import matplotlib.pyplot as plt
    subset=['Oase1','UstIshim','Tianyuan','Kostenki14','GoyetQ116-1','SunghirIII','Yana_old','Malta1']
    idx=[names.index(n) for n in subset]
    fig,axes=plt.subplots(1,2,figsize=(10,4.7),layout='constrained')
    for ax,vals,title in zip(axes,[z[:,names.index('Tianyuan'),idx],x[:,idx]],
        ['Tianyuan versus each reference','Earlier versus later at Bacho Kiro']):
        ax.axvspan(-3,3,color='#e7edf0')
        ax.axvline(0,color='#879396',lw=1)
        for i,r in enumerate(vals):
            ax.scatter(r,np.arange(len(idx))+(i-1)*.12,color='#20687a' if i<3 else '#b54825',
                       marker='o' if i<3 else 'D',s=30,label={0:'Earlier',3:'Later'}.get(i))
        ax.set(yticks=range(len(idx)),yticklabels=subset,title=title,xlabel='Signed Z score',xlim=(-18,9))
        ax.invert_yaxis()
        ax.spines[['top','right','left']].set_visible(False)
    axes[0].legend(loc='upper left',frameon=False)
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
