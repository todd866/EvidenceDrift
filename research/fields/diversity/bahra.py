"""Bahra 1 ceramic chemistry from public supplementary tables S2-S4."""
import sys
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
import pymupdf


def read(root):
    with zipfile.ZipFile(root/'ware1.docx') as doc:
        tree = ET.fromstring(doc.read('word/document.xml'))
    def table(i):
        return [[''.join(c.itertext()).strip() for c in r.findall('{*}tc')]
                for r in list(tree.iterfind('.//{*}tbl'))[i].findall('{*}tr')[1:]]
    dates = table(2)
    limits = [int(a) for row in dates for pair in re.findall(r'(\d{4})–(\d{4})',row[4]) for a in pair]
    print('dates, shell, earliest and latest reported boundaries BC',len(dates),
          sum(r[1].startswith('Marine shell') for r in dates),max(limits),min(limits))
    with pymupdf.open(root/'ware2.pdf') as doc:
        s = [a.strip() for a in doc[0].get_text().splitlines()]
    elements = np.array(s[2:28])
    rows = np.array(s[28:1344]).reshape(47,28)
    assert list(rows[:,0])==['Clay sample']*7+['Ubaid Ware']*20+['Coarse Red Ware']*20
    ids = rows[:,1]
    listed = [r[1] for r in table(3)]
    assert len(set(listed))==40 and set(listed)-set(ids)=={'U1'}
    assert sum(ids=='U10')==2 and len(set(ids))==46
    x = rows[:,2:].astype(float)
    print([(str(ids[i]),str(elements[j]),float(x[i,j])) for i,j in zip(*np.where(x<=0))])
    assert x.min()>=0 and len(np.unique(x,axis=0))==47
    for start,pos in [(7,1346),(27,1457)]:
        summary = np.array(s[pos:pos+26],float)
        print('max absolute difference from printed means',round(np.abs(x[start:start+20].mean(0)-summary).max(),5))
    return ids,elements[elements!='Ni'],x[:,elements!='Ni']


def clr(x):
    v = np.log(x)
    return v-v.mean(1,keepdims=True)


def distances(train,y,query,mode):
    if mode=='standard':
        scale = train.std(0)
    else:
        scale = np.ones(train.shape[1])
    center = np.stack([train[y==i].mean(0) for i in [0,1]])
    return np.linalg.norm((query[:,None,:]-center)/scale,axis=2)


def check(ids,x,mode):
    y = (np.char.startswith(ids,'L')).astype(int)
    fired = ~np.char.startswith(ids,'P')
    errors = []
    ranks = []
    for i in np.flatnonzero(fired):
        keep = fired&(ids!=ids[i])
        dist = distances(x[keep],y[keep],x[[i]],mode)[0]
        if dist.argmin()!=y[i]:
            errors.append(ids[i])
        ranks.append(dist[y[i]])
    d = distances(x[fired],y[fired],x[~fired],mode)
    print('correct',fired.sum()-len(errors),'of',fired.sum(),'errors',*errors)
    print('clay, Ubaid distance, red distance, number of held-out own distances smaller than nearest')
    for n,pair in zip(ids[~fired],d):
        print(n,*('%.3f'%t for t in pair),int(sum(np.array(ranks)<pair.min())))
    print('geological samples nearest to P2, then distances')
    sub = ~fired&(ids!='P2')
    scale = x[fired].std(0) if mode=='standard' else 1
    gap = np.linalg.norm((x[sub]-x[ids=='P2'])/scale,axis=1)
    print(*(f'{ids[sub][i]}={gap[i]:.3f}' for i in np.argsort(gap)))
    return d


def main(root):
    ids,els,x = read(root)
    for label,remove in [('all',[]),('noPb',['Pb']),('reduced','Pb Ca Sr Ba Na P K Mg'.split())]:
        v = x[:,~np.isin(els,remove)]
        for mode,values in [('standard',v),('clr',clr(v))]:
            print(label,mode)
            check(ids,values,mode)
    print('without both U10')
    keep = ids!='U10'
    check(ids[keep],clr(x[keep]),'clr')


    if len(sys.argv)>2:
        plot(ids,x,sys.argv[2])


def plot(ids,x,path):
    import matplotlib.pyplot as plt
    fig,axes = plt.subplots(1,2,figsize=(9,4.6))
    fired = ~np.char.startswith(ids,'P')
    y = np.char.startswith(ids,'L').astype(int)
    for ax,mode,v,title in zip(axes,['standard','clr'],[x,clr(x)],['Standardised concentrations','Centred log ratios']):
        d = distances(v[fired],y[fired],v,mode)
        high = d.max()*1.08
        ax.plot([0,high],[0,high],ls=':',color='#666')
        for val,color,name in [(0,'#1c7182','Ubaid'),(1,'#ab532b','Coarse Red')]:
            z = d[fired&(y==val)]
            ax.scatter(*z.T,s=29,color=color,label=name,alpha=.72)
        for label,point in zip(ids[~fired],d[~fired]):
            ax.scatter(*point,marker='x',s=30,color='#1f2130')
            if label!='P2':
                continue
            offset = (6,-2) if mode=='standard' else (5,5)
            ax.annotate(label,point,xytext=offset,textcoords='offset points',fontsize=8)
        ax.set(xlim=(0,high),ylim=(0,high),xlabel='Distance to Ubaid average',ylabel='Distance to Coarse Red average')
        ax.set_title(title,loc='left',weight='bold')
        ax.spines[['right','top']].set_visible(False)
    axes[0].legend(frameon=False,loc='upper left')
    fig.tight_layout()
    fig.savefig(path,dpi=130)


if __name__=='__main__':
    main(Path(sys.argv[1]))
