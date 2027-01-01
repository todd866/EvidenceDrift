"""Public aggregate counts and chart measurements from Pagani et al. (2015)."""
import sys
from pathlib import Path
from hashlib import sha256
import numpy as np
import pymupdf

# Figure 2, order of colours from the top of B, ending with all three.
COUNTS=np.array([1776,2156,2590,1890,1322,1474,29933])
FOLD=np.array([[117,73,95,104,70,70,102],
               [129,80,87,114,66,69,102],
               [96,76,63,89,55,58,105],
               [125,82,82,115,64,66,102]])
OCC=COUNTS*np.array([1,1,1,2,2,2,3])
PANELS=['CEU','TSI','CHB','TSI+CHB']
# S4 columns 4, 8, 9. Simulated non-African share, incorrect inclusion
# and incorrect exclusion as percentage points of all sites.
MASK=np.array([[51,4,13.3],[79,6.6,5],[77,6.7,5.9],[51,5.4,15],[52,2.5,13]])
FILES=[('PMC4457944.1.pdf','8a6dbeb883334fdf09e0a89c5c85abcb422e081f86c90764bc886644c1bcad75',2),
       ('mmc1.pdf','788e05bad38267b042cb722a2cc4cc007bdff011910aa3bcc12bb50b65a23e94',7)]


def read(root):
    for name,digest,page in FILES:
        path=root/('nile'+name)
        assert sha256(path.read_bytes()).hexdigest()==digest
        with pymupdf.open(path) as doc:
            img,=doc[page].get_images()
            pix=pymupdf.Pixmap(doc,img[0])
            yield np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width,3).astype(int)


def baseline(image):
    assert image.shape==(1010,1340,3)
    # First stacked bar. Boundaries within manually located windows.
    strip=np.median(image[:,765:788],axis=1)
    delta=np.abs(np.diff(strip,axis=0)).max(axis=1)
    edges=[]
    for y in [112,138,169,206,261,300,342]:
        edge=y-4+delta[y-4:y+5].argmax()
        assert delta[edge]>55
        edges.append(edge+1)
    # The displayed scale spans 75% to 100%.
    floor=490+np.sum(image[490:500,706:1335].mean(axis=-1)<226,axis=1).argmax()
    shares=np.diff(edges)/((floor-edges[0])*4)
    return np.r_[shares,1-shares.sum()]


def bars(image,offset=0):
    assert image.shape==(519,1785,3)
    # S6 A and B have different y scales. Columns are group and error level.
    out=np.zeros((2,4,2,3))
    for panel,(start,stride,step,base,top,scale) in enumerate(
            [(108,149.5,14.2,434,18,.9),(1044,141,13.4,439,20,1)]):
        for j in range(4):
            for i in range(6):
                x=round(start+stride*j+step*i)+offset
                rows=np.where(np.ptp(image[:base,x],axis=1)>55)[0]
                assert rows[-1]==base-1
                out[panel,j,i//3,i%3]=(base-rows[0])*scale/(base-top)
    return out


def main(root,out):
    import matplotlib.pyplot as plt
    fig2,s6=read(root)
    base=baseline(fig2)
    raw=COUNTS/COUNTS.sum()
    print('2A counts',COUNTS,'total',COUNTS.sum())
    print('2A %',np.round(raw*100,3),'2B %',np.round(base*100,3))
    occ=OCC/OCC.sum()
    print('panel occurrences',OCC,'total',OCC.sum(),'%',np.round(100*occ,3))
    print('weighted sums with 2A counts, occurrences and 2B bars, target 1 +/- .005')
    for name,row in zip(PANELS,FOLD/100):
        print(name,f'{row@raw:.6f}',f'{row@occ:.6f}',f'{row@base:.6f}')
    print('S4 row, retained %, included error as % of retained')
    for i,(p,x,y) in enumerate(MASK):
        keep=100-p-y+x
        print(i+1,f'{keep:.1f}',f'{100*x/keep:.2f}')
    heights=bars(s6)
    print('S6 percentages by frequency bin: absent, low, middle, high')
    for panel,h in zip(['TSI+CHB','GIH'],heights):
        for error in range(3):
            print(panel,[0,10,50][error])
            for group,v in zip(['Egypt','Ethiopia'],h[:,:,error].T):
                print(group,np.round(100*v,2),'any',round(float(100*(1-v[0])),2))
    print('illustrative pooled mean frequency bounds using normalised baseline bars (%)')
    for v in heights[0,:,:,0].T:
        print(np.round(100*(v/v.sum())@np.array([[0,0],[.01,.05],[.06,.10],[.10,1]]),3))
    fig,axes=plt.subplots(1,3,figsize=(10.5,4.2),layout='constrained')
    x=np.arange(4)
    for dx,r,label,c in [(-.19,raw,'2A counts','#a14521'),(.19,occ,'Occurrences','#146969')]:
        axes[0].bar(x+dx,(FOLD@r)-100,width=.38,label=label,color=c)
    axes[0].axhspan(-.5,.5,color='gray',alpha=.15)
    axes[0].set(xticks=x,xticklabels=PANELS,title='Do the shares sum to 100%?',
                ylabel='Difference in percentage points')
    axes[0].tick_params(axis='x',labelrotation=25)
    axes[0].legend(loc='lower left')
    for j,(ax,v,title) in enumerate(zip(axes[1:],[1-heights[0,0],heights[0,-1]],
                                        ['Seen at least once','Above 10% frequency'])):
        for y,c,label in zip(v,['#146969','#a14521'],['Egypt','Ethiopia']):
            ax.plot(range(3),100*y,'o-',color=c,label=label)
        ax.set(xticks=range(3),xticklabels=['0%','10%','50%'],xlabel='Mask perturbation in S6A',
               title=title,ylabel='Panel-specific types (%)',ylim=(0,[42,10][j]))
        ax.legend(loc='lower left' if j==0 else 'upper left')
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
