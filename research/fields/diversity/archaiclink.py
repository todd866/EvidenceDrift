"""Sensitivity of the human-archaic contrast in Figure 5, in differences per 10 kb."""
from pathlib import Path
import sys
import numpy as np
from cobraafit import source


def extract(root):
    with source(root,'cmain') as doc:
        drawings = doc[5].get_drawings()
    boxes = [v['rect'] for v in drawings if v['type']=='f' and 204<v['rect'].width<206]
    if len(boxes)!=2:
        raise ValueError('panels')
    for box in sorted(boxes,key=lambda b:b.x0):
        points = []
        for v in drawings:
            r = v['rect']
            if v['type']!='fs' or not .8<r.width<1 or not .8<r.height<1:
                continue
            x,y = (r.x0+r.x1)/2,(r.y0+r.y1)/2
            if box.x0-.01<=x<=box.x1+.01:
                points.append((.4+.6*(x-box.x0)/box.width,50*(box.y1-y)/box.height,v['fill'][0]))
        x,y,c = np.array(points).T
        if x.max()>1.0001 or x.min()<.4 or y.min()<-.001:
            raise ValueError('scale')
        yield np.minimum(x,1),np.maximum(y,0),c


def minimum(a,b,L,H):
    """Lower bound under constant within-source distances. a,b are A shares."""
    if not (0<=a<b<=1 and L>H>0):
        raise ValueError('contrast')
    return (L-H)/(b*L-a*H)


def excess(a,b,L,H,q=.5):
    """Extra low-A divergence needed at fixed high-A mean to permit q."""
    return max(0,L-H*(1-q*a)/(1-q*b))


def contrast(x,y,lo=.6,hi=.9):
    u,v = x<lo,x>=hi
    return (x[u].mean(),x[v].mean(),y[u].mean(),y[v].mean())


def sorting(cv, n=400000):
    """Fixed tree, no ancestry classes. Rank by noisy diploid difference count."""
    rng = np.random.default_rng(591)
    sigma = np.sqrt(np.log1p(cv**2))
    multiplier = rng.lognormal(-sigma**2/2,sigma,n)
    # Two equal human tips, external path from their MRCA to the archaic.
    tip1,tip2,outside,independent = rng.poisson(np.array([5,5,9,14])[:,None]*multiplier)
    order = np.argsort(tip1+tip2+rng.random(n))
    low,high = order[-round(.18*n):],order[:round(.59*n)]
    def means(d):
        return d[low].mean(),d[high].mean()
    return means(tip1+tip2),means(tip1+outside),means(independent)


def main(root):
    for name,(x,y,c) in zip(('Altai','Denisovan'),extract(root),strict=True):
        print(name,'raw marks',len(x),'y above plot',sum(y>50),'min x',round(min(x),4))
        visible = (y>=0)&(y<=50)
        cases = [('primary',visible,.6,.9),('all',x>0,.6,.9),
                 ('inner',visible,.55,.95),('wide',visible,.7,.8),
                 ('clip30',visible,.6,.9),('omit extremes',visible&(x>=.5)&(x<.99),.6,.9)]
        print('case nLow nHigh xLow xHigh dLow dHigh floor excess')
        for label,use,lo,hi in cases:
            z = np.minimum(y,30) if label=='clip30' else y
            args = contrast(x[use],z[use],lo,hi)
            print(label,sum(use&(x<lo)),sum(use&(x>=hi)),*(f'{i:.4f}' for i in (*args,minimum(*args),excess(*args))))
        a,b,L,H = contrast(x[visible],y[visible])
        for err in (0,.05,.1,.2,a):
            low,high = max(0,a-err),min(1,b+err)
            print(f'fraction error {err:.4f} floor={minimum(low,high,L,H):.4f} excess={excess(low,high,L,H):.4f}')
        for label,masks in [('single series',[c==i for i in np.unique(c)]),
                            ('omit one series',[c!=i for i in np.unique(c)])]:
            bounds = [minimum(*contrast(x[v&visible],y[v&visible])) for v in masks]
            print(label,len(bounds),f'{min(bounds):.4f}..{max(bounds):.4f}',sum(t>.5 for t in bounds),'above half')
        print('quarter error in both distances',round(minimum(a,b,L-.25,H+.25),4))
        print('symmetric distance error to allow half',round((L*(2-b)-H*(2-a))/(4-a-b),4))


    print('fixed tree CV | H low/high | same-sites D low/high | independent-sites D low/high')
    for cv in (0,.1,.2,.3,.4,.5):
        print(cv,*(f'{v:.3f}' for pair in sorting(cv) for v in pair))


if __name__=='__main__':
    main(Path(sys.argv[1]))
