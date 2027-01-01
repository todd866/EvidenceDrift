"""Aggregate checks of qpAdm summaries and the geometry of Figure 4b."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
import openpyxl
import pymupdf
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist

SOURCES=['NUE001','Morocco_MN','Levant_BA','Caucasus_BA','Greece_Minoan','Iran_BA',
         'Ethiopia_4500BP.SG','Congo_Kindoki_Protohistoric']
COLORS=np.array([[.93,.17,.17],[0,.61,.45],[.83,.36,0],[.94,.89,.25],[0,0,0],
                 [.33,.9,.91],[.53,.46,.89],[.96,.56,.73]])


def workbook(root):
    path=root/'niletime.xlsx'
    assert sha256(path.read_bytes()).hexdigest()=='25dcdf641bb9123f10ce29f8999b408b45b08ee170f26ddf0e4ef11073f18eda'
    book=openpyxl.load_workbook(path,data_only=True,read_only=True)
    by_target=defaultdict(list)
    for t,p,*row in book['Full qpAdm present-day'].iter_rows(min_row=5,values_only=True):
        group=by_target[t]
        if p=='NA':
            continue
        v=np.zeros(8)
        for label,prop in zip(row[:3],row[3:6]):
            v[SOURCES.index(label)]=prop
        assert p>.05 and abs(v.sum()-1)<1e-8 and (v>0).sum()==3
        group.append((p,v))
    groups=[sorted(g,key=lambda r:-r[0]) for g in by_target.values() if g]
    early=list(book['Full qpAdm BA'].values)[5]
    later=list(book['Full qpAdm TIP'].values)[4:]
    book.close()
    return len(by_target),groups,early,later


def figure(root):
    path=root/'nuw.pdf'
    assert sha256(path.read_bytes()).hexdigest()=='18d8386506a95fbe5630850358ddc204dbb82cc934e38b62420204b615ddeb30'
    bars=defaultdict(lambda:np.zeros(8))
    with pymupdf.open(path) as doc:
        for b in doc[4].get_drawings():
            r=b['rect']
            if b['fill'] and 169<r.x0<539 and 73<r.y0<186 and 3<r.width<7:
                dist=np.linalg.norm(COLORS-b['fill'],axis=1)
                assert dist.min()<.02
                bars[round(r.x0,1)][dist.argmin()]+=r.height
    vals=np.stack(list(bars.values()))
    assert np.all((vals>0).sum(axis=1)==3)
    return vals/vals.sum(axis=1,keepdims=True)


def substitutions(groups,i,j):
    changes=[]
    for group in groups:
        pairs=[(abs(v[i]-w[j]),min(p,q)) for p,v in group for q,w in group
               if v[i]>0 and w[j]>0 and v[j]==w[i]==0 and
               np.array_equal(np.delete(v>0,[i,j]),np.delete(w>0,[i,j]))]
        if pairs:
            changes.append(max(pairs,key=lambda pair:pair[1])[0])
    return np.array(changes)


def envelope(groups,cols):
    a=np.array([[min(vals),vals[0],max(vals)] for g in groups
                if (vals:=[v[cols].sum() for p,v in g])])
    return (a>0).sum(axis=0),100*a.mean(axis=0)


def ancient(early,later):
    assert early[1:3]==('Mesopotamia_Neolithic','Morocco_MN')
    assert [r[1] for r in later[:7]]==['Levant_BA','Morocco_MN','NUE001','Levant_BA',
                                       'Levant_BA','Mesopotamia_Neolithic','Morocco_MN']
    q=early[4]
    local=later[2][2]
    implied=np.array([local*(1-q),local*q,1-local])
    direct=np.array([later[i][2] for i in [6,5,4]])
    se=np.array([later[i][3] for i in [6,5,4]])
    # If M + X + L = 1 exactly, Var(L) = Var(M) + Var(X) + 2Cov(M,X).
    covariance=(se[2]**2-se[0]**2-se[1]**2)/2
    return implied,direct,se,covariance/(se[0]*se[1])


def main(root,out):
    import matplotlib.pyplot as plt
    n,groups,early,later=workbook(root)
    chart=figure(root)
    top=np.stack([g[0][1] for g in groups])
    full=np.stack([v for g in groups for _,v in g])
    print('targets, fitted, multiple, accepted rows, drawn bars',n,len(groups),
          sum(len(g)>1 for g in groups),len(full),len(chart))
    print('range when included: highest p, all rows, Figure 4b (%)')
    for i,name in enumerate(SOURCES):
        print(name,*[np.round([100*a[a[:,i]>0,i].min(),100*a[:,i].max()],2) for a in [top,full,chart]])
    for a in [top,full]:
        d=cdist(chart,a,'chebyshev')
        i,j=linear_sum_assignment(d)
        print('models, matches within .01 pp, max discrepancy pp',len(a),sum(d[i,j]<=.0001),
              round(float(d[i,j].max()*100),4))
    print('all, highest p, any model counts and equal-target mean share extremes (%)')
    keys=[[0],[1],[2],[3],[6],[7],[0,1],[2,3],[6,7]]
    for key in keys:
        count,mean=envelope(groups,key)
        print(key,count,mean.round(2))
    print('matched substitution counts and absolute shift quartiles pp')
    for i,j in [(0,1),(2,3),(6,7)]:
        changes=substitutions(groups,i,j)
        print(i,j,len(changes),np.percentile(100*changes,[25,50,75]).round(2))
    print('stricter p cut, targets and counts for Nuwayrat')
    for cutoff in [.05,.1,.2]:
        selected=[[r for r in g if r[0]>cutoff] for g in groups if g[0][0]>cutoff]
        print(cutoff,len(selected),envelope(selected,[0])[0])
    implied,direct,se,rho=ancient(early,later)
    print('Morocco, Mesopotamia, Levant: substituted, direct, SE',implied,direct,se)
    print('correlation Mesopotamia-Levant',round(float((se[0]**2-se[1]**2-se[2]**2)/(2*se[1]*se[2])),4))
    print('correlation Morocco-Mesopotamia',round(float(rho),4))
    fig,ax=plt.subplots(1,2,figsize=(10.5,4.6),layout='constrained')
    names=['Nuwayrat','Morocco','Levant','Caucasus','Mota','Congo']
    for i,key in enumerate(keys[:6]):
        count,mean=envelope(groups,key)
        for a,(low,best,high) in zip(ax,[count,mean]):
            a.plot([low,high],[i,i],color='#14716d',lw=5,solid_capstyle='round')
            a.scatter(best,i,s=52,facecolor='#db712f',edgecolor='white',zorder=4)
    for a,label in zip(ax,['Number of fitted samples','Mean share across 78 fitted samples (%)']):
        a.set(yticks=range(6),yticklabels=names,xlabel=label,xlim=(0,80),ylim=(5.6,-.6))
        a.spines[['top','right']].set_visible(False)
    fig.suptitle('Choosing among reported models • orange marks highest p per sample')
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
