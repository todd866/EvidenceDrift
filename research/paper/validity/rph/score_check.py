"""Test a logistic fit from grouped observations without assigning individual ages."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import sys

from visibility import COEF

PDF = 'ca5bd7f54eebe510a3fa04a854db4573ba2a7f0080f0fcd32cebc23800458b01'
IMAGE = '461f685a96697f983e5a50c90d642fca08169cee2efdfec85e5f3cee41d8d925'


def image(path):
    import pymupdf
    from PIL import Image
    if sha256(path.read_bytes()).hexdigest()!=PDF:
        raise ValueError('PDF changed')
    with pymupdf.open(path) as pdf:
        page=pdf[3]
        data=pdf.extract_image(page.get_images()[0][0])['image']
        if sha256(data).hexdigest()!=IMAGE:
            raise ValueError('Figure 2 changed')
        return Image.open(BytesIO(data)).convert('RGB')


def bars(im, threshold=50, dy=0):
    """Read NA, 95+, 90–94 down to 0–4, with independent facet scales."""
    if im.size!=(2056,1016):
        raise ValueError('pixel coordinates require original graphic')
    out={}
    for group,(z,scale) in enumerate([(529,3.77),(937.5,4.57)]):
        for female in [True,False]:
            counts=[]
            for i in range(21):
                y=72+39*i+dy
                if female:
                    xs=range(80 if not group else 738,int(z)+1)
                else:
                    xs=range(int(z),729 if not group else 1383)
                widths=[]
                for x in xs:
                    r,_,b=im.getpixel((x,y))
                    if (r-b if female else b-r)>threshold:
                        widths.append(abs(x-z)+.5)
                counts.append(round(max(widths,default=0)/scale))
            out[group,female]=counts
    return out


def ticks(age,female):
    """Outward-rounded ceiling, in thousandths. Use exact integer arithmetic."""
    if not 0<=age<=95:
        raise ValueError('closed bands only')
    eta=-308550+2635*age+female*(-50850+1750*age)
    power=1600000**16
    denom=power+(1600000-eta)**16
    return (1000*power+denom-1)//denom


def bound(hist,error):
    if error<0 or len(hist)!=4 or any(len(v)!=21 for v in hist.values()):
        raise ValueError('invalid histogram')
    return sum(max(0,n-error)*(1000-ticks(95-5*i,f))
               for (_,f),counts in hist.items() for i,n in enumerate(counts[2:]))


def midpoint(hist):
    """Illustrative grouped fit, not a recovery of the source records."""
    import numpy as np
    from scipy.special import expit
    X=[]; size=[]; cases=[]
    for f in (0,1):
        for i in range(20):
            age=97-5*i
            X.append((1,age,f,age*f))
            cases.append(hist[0,f][1+i])
            size.append(hist[0,f][1+i]+hist[1,f][1+i])
    X=np.array(X)
    n=np.array(size)
    y=np.array(cases)
    b=np.zeros(4)
    for _ in range(30):
        p=expit(X@b)
        info=X.T@((n*p*(1-p))[:,None]*X)
        step=np.linalg.solve(info,X.T@(y-n*p))
        b+=step
        if max(abs(step))<1e-10:
            break
    else:
        raise ValueError('fit failed to converge')
    def ll(p):
        return y@np.log(p)+(n-y)@np.log1p(-p)
    return b,1-ll(expit(X@b))/ll(np.full(len(n),y.sum()/n.sum())),n@expit(X@COEF)


def check(folder):
    im=image(folder/'ntr/niss.pdf')
    hist=bars(im)
    text=Path(__file__).with_name('ScoreCheck.lean').read_text()
    for f,label in [(False,'men'),(True,'women')]:
        for key,expected in [(label,[ticks(95-5*j,f) for j in range(19)]),
                             (label+'No',hist[0,f][2:]),(label+'Yes',hist[1,f][2:])]:
            line=re.search(r'def '+key+r' := \[([0-9,]+)\]',text)
            if not line or list(map(int,line[1].split(',')))!=expected:
                raise ValueError(key)
    print('panel counts and unknown ages',
          [(sum(c),c[0]) for c in hist.values()])
    sensitivity=[bars(im,t,j) for t in (35,50,70) for j in (-4,0,4)]
    diff=max(abs(a-b) for h in sensitivity for k in h for a,b in zip(h[k],hist[k]))
    print('maximum pixel-reading shift in counts',diff)
    print('lower bounds x1000',[bound(hist,i) for i in range(5)])
    if diff>3 or bound(hist,3)!=1361665:
        raise ValueError('calibration')
    print('midpoint fit, McFadden R2, printed-model total',midpoint(hist))


if __name__=='__main__':
    check(Path(sys.argv[1]))
