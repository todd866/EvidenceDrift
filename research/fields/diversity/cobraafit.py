"""Reconcile aggregate panels and training/test summaries from Cousins et al."""
from hashlib import sha256
from pathlib import Path
import re
import sys
import numpy as np
import pymupdf

HASHES = {'cmain':'72db9fda8b617824c5d5d71d32da1f8a962451c275f219019ff35cc929292cb3',
          'csup':'f741a1a088ccd33d57f3cbe0eb5bd9cd7e856e1ee75cd05588961321f77b544a'}


def source(root,name):
    raw = (root/name).read_bytes()
    if sha256(raw).hexdigest()!=HASHES[name]:
        raise ValueError(name)
    return pymupdf.open(stream=raw,filetype='pdf')


def tables(s):
    def text(page):
        return ' '.join(s[page].get_text().split()).split('Supplementary Table')[0]
    a = re.findall(r'([A-Z]{3}), (\w+) (\d+) (\d+) (\d+)',text(16))
    b = re.findall(r'([A-Z]{3}) (\w+) ([\d.]+) (\w+) ([\d.]+)',text(17))
    if len(a)!=26 or len(b)!=26 or len({row[i] for row in b for i in (1,3)})!=52:
        raise ValueError('table size or repeated ID')
    for (code,who,u,v,d),(label,train,score,_,_) in zip(a,b):
        if (code,who)!=(label,train) or int(u)-int(v)!=int(d):
            raise ValueError('table join')
    return [r[0] for r in b], np.array([[float(r[2]),float(r[4]),float(t[4])] for r,t in zip(b,a)]).T


def panel(page,top,split,bottom,n,axis_x,zero_index=0,bars=False):
    # Infer calibration from the left ticks in each panel. Use marker centres.
    ticks,pts = [[],[]],[[],[]]
    for v in page.get_drawings():
        r = v['rect']
        x,y = (r.x0+r.x1)/2,(r.y0+r.y1)/2
        if not top<y<bottom:
            continue
        j = int(y>split)
        if abs(r.x1-axis_x)<.05 and 2.8<r.width<3.1 and r.height<.01:
            ticks[j].append(y)
        if v['type']!='fs' or x<axis_x:
            continue
        if bars:
            if 3<r.width<3.02 and r.height<.01 and r.x0>axis_x:
                pts[j].append((r.x0,y))
        elif .8<r.width<1 and .8<r.height<1:
            if not (top==470 and 503<y<522 and x<229.5):
                pts[j].append((x,y))
    results = []
    for j in (0,1):
        ordered = sorted(set(pts[j]))
        if bars:
            if len(ordered)!=2*n:
                raise ValueError("bar halves")
            ordered = [(x,y) for (a,b),(x,y) in zip(ordered[::2],ordered[1::2])
                       if abs(x-a-3.006)<.01 and abs(b-y)<.01]
        if len(ordered)!=n:
            raise ValueError((top,j,len(ordered)))
        x,y = np.array(ordered).T
        if np.ptp(np.diff(x))>.01:
            raise ValueError('marker pitch')
        if j==0:
            previous = x
        elif not np.allclose(x,previous,atol=.01):
            raise ValueError('unpaired panels')
        ticks[j].sort(reverse=True)
        step = -np.diff(ticks[j])
        if len(step)!=(5 if j else (2 if zero_index else 3)) or np.ptp(step)>.01:
            raise ValueError(('ticks',top,ticks[j]))
        results.append((ticks[j][0 if j else zero_index]-y)*(.1 if j else 500)/step.mean())
    return np.array(results)


def changes(a,b,tolerance):
    i,j = np.triu_indices(len(a),1)
    first,second = a[i]-a[j],b[i]-b[j]
    keep = (abs(first)>tolerance)&(abs(second)>tolerance)
    return int(sum(keep & (first*second<0))),int(sum(keep))


def audit(root):
    with source(root,'cmain') as m, source(root,'csup') as s:
        codes,(train,test,aic) = tables(s)
        if [t[4] for t in sorted(m[4].get_text('words')) if 349<t[1]<351 and t[4] in codes]!=codes:
            raise ValueError('axis labels')
        for pg,y in ((9,580),(10,518),(9,278)):
            words = sorted(s[pg].get_text('words'))
            if [w[4] for w in words if abs(w[1]-y)<1.5 and w[4] in codes]!=codes:
                raise ValueError('supplement labels')
        main = panel(m[4],235,292,346,26,220.236)
        hgdp = panel(s[6],367,425,477,19,219.112)
        fixed = panel(s[9],145,212,277,26,337.463,1)
        full = panel(s[9],470,528,580,26,220.616)
        removed = panel(s[9],470,528,580,26,220.616,bars=True)
        theta = panel(s[10],380,450,516,26,219.112)
    print('panel | n | positive gain | gain min median max | gamma % min mean median max')
    for label,(gain,g) in [('main',main),('HGDP',hgdp),('constant A',fixed),('mask retained',full),
                           ('mask removed',removed),('theta inferred',theta)]:
        print(label,len(g),sum(gain>0),*(f'{v:.1f}' for v in (gain.min(),np.median(gain),gain.max())),
              *(f'{100*v:.3f}' for v in (g.min(),g.mean(),np.median(g),g.max())))
    return train,test,aic,codes,main,hgdp,fixed,full,removed,theta


def report(root):
    train,test,aic,codes,main,hgdp,fixed,full,removed,theta = audit(root)
    print('training/test min median max positive')
    for v in (train,test):
        print(v.min(),np.median(v),v.max(),sum(v>0))
    print('test below train',sum(test<train),'median paired change',round(np.median(test-train),2))
    print('max AIC discrepancy',round(max(abs(aic-(2*train-8))),2))
    for label,arr in [('main',main),('S11',full)]:
        delta = abs(arr[0]-train)
        print(label,'within 0.2',sum(delta<.2),'largest discrepancy',codes[delta.argmax()],
              round(arr[0,delta.argmax()],2),train[delta.argmax()])
    for name,other in [('S11',full),('removed',removed),('theta',theta)]:
        print(name,'vs main median/max absolute gamma change pp',
              *(f'{v:.3f}' for v in np.quantile(abs(main[1]-other[1])*100,[.5,1])))
        print(name,'reversals/eligible pairs at 0, 0.1 and 0.5 pp',
              *(changes(main[1],other[1],eps) for eps in (0,.001,.005)))
    print('theta changes larger than full main range',sum(abs(theta[1]-main[1])>np.ptp(main[1])))
    print('constant A nearest zero',round(min(abs(fixed[0])),2))
    print('max change in mean dropping any one point pp',round(np.max(abs(main[1]-main[1].mean()))*100/25,4))


if __name__=='__main__':
    report(Path(sys.argv[1]))
