"""Read the bars in Fig S2 and bound bone-level prevalence contrasts."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import sys
import pymupdf
import numpy as np
import matplotlib.pyplot as plt


def digitize(pdf, threshold=95, base=1019, scale=6.49):
    assert sha256(pdf.read_bytes()).hexdigest()=='1f3035bf6a4c0ae5020c05c31e215c065b7e530783938bd4f146d6eef67c1dc1'
    with pymupdf.open(pdf) as doc:
        page=doc[2]
        assert 'Fig. S2' in page.get_text()
        pix=pymupdf.Pixmap(doc,page.get_images()[0][0])
        assert (pix.width,pix.height)==(2062,1140)
        r,g,b=np.asarray(pix.samples_mv).reshape(1140,2062,3).astype(int).transpose(2,0,1)
    colored=(np.maximum(r,g)-b>threshold)
    colored[:550]=False
    series=[]
    for start,step,length in [(153,97.2,9),(1217,146.6,6)]:
        row=[]
        for i in range(length):
            center=round(start+step*i)
            ys=np.flatnonzero(colored[:,center-14:center+15].sum(axis=1)>3)
            row.append(round((base-int(ys.min()))/scale) if ys.size else 0)
        series.append(row)
    return series


def bounds(series, cap, first_late=4):
    # DP on totals of (early bones, late bones). For each key retain
    # smallest and largest possible positive count in each time group.
    groups=[]
    for late in [False,True]:
        states={0:(0,0)}
        for row in series:
            for week,m in enumerate(row,1):
                if (week>=first_late)!=late:
                    continue
                new={}
                for n,(low,high) in states.items():
                    for k in (2,3):
                        if k*cap<m:
                            continue
                        l,h=new.get(n+k,(100,0))
                        new[n+k]=(min(l,low+(m+cap-1)//cap),max(h,high+min(k,m)))
                states=new
        groups.append(states)
    out=[]
    for n,(lo,hi) in groups[0].items():
        if 37-n in groups[1]:
            a,b=groups[1][37-n]
            out.append((Fraction(a,37-n)-Fraction(hi,n),Fraction(b,37-n)-Fraction(lo,n),n))
    if out:
        return min(x[0] for x in out),max(x[1] for x in out)


def main(chart,pdf):
    series=digitize(pdf)
    for row in series:
        print(row,'sum mean sd',sum(row),round(np.mean(row),6),round(np.std(row,ddof=1),6))
    early=sum(sum(row[:3]) for row in series)
    late=sum(sum(row[3:]) for row in series)
    print('early late min ratio',early,late,Fraction(late*12,early*25))
    for k in (2,3,4,5,6):
        print('first late week, uncapped gap',k,*bounds(series,62,k))
    caps=list(range(1,63))
    intervals=[(cap,bounds(series,cap)) for cap in caps if bounds(series,cap)]
    for cap,(lo,hi) in intervals:
        print('cap and late minus early',cap,lo,hi,round(float(lo),6),round(float(hi),6))
    fig,(a,b)=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
    for row,lab in zip(series,['Autumn','Spring']):
        a.plot(range(1,len(row)+1),row,'o-',label=lab)
    a.set(xlabel='Week of outdoor exposure',ylabel='Count in Figure S2',title='Marks with nearly parallel inclination')
    a.legend(frameon=False)
    x=[c for c,_ in intervals]
    y,z=np.array([[float(l),float(h)] for _,(l,h) in intervals]).T*100
    b.fill_between(x,y,z,color='#cee3ec')
    b.plot(x,y,color='#126174')
    b.axhline(0,color='black',lw=1)
    b.set(xlabel='Assumed maximum marks per bone',ylabel='Late minus early (percentage points)',
          title='Possible change in share of bones marked')
    fig.savefig(chart,dpi=145)


if __name__=='__main__':
    main(sys.argv[1],Path(sys.argv[2]))
