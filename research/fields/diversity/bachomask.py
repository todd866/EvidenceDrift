"""Compare the Fu mask to published tracks at figure resolution."""
from hashlib import sha256
from pathlib import Path
import sys
import io
import re
import numpy as np
from PIL import Image
import pymupdf

HASH={
'fu.pdf':'83a43d40f8cc54db1cf53ccc89ba6b800f89a75fa509f9ee8803ecd9f152b310',
'main.pdf':'f065aa7929359c2bff8215f1151e18f00407f3834bba548e17638449ff89c2c1',
'v22.pdf':'ed09ccf809a5cbe7cea0084cc0fb202936a6c1625c674f84367902af982ae2ec',
'hg19':'b404927655a4aada254ea94ad4da0c8901ed0737e67a0dcabedf673354b1f505'}
PANELS={'Oase':(863,629),'early A':(236,629),'early B':(1488,63),'early C':(862,63),'later':(1488,629)}


def read(root):
    for name,h in HASH.items():
        assert sha256((root/name).read_bytes()).hexdigest()==h
    sizes=dict(line.split() for line in (root/'hg19').read_text().splitlines())
    lengths=[int(sizes['chr'+str(i)])/1e6 for i in range(1,23)]
    with pymupdf.open(root/'fu.pdf') as doc:
        table=doc[14].get_text().split('Genetic span (cM)')[-1]
        rows=np.array(table.split(),float).reshape(7,5)
    np.testing.assert_allclose(rows[:,2]-rows[:,1],rows[:,3],atol=.0011)
    with pymupdf.open(root/'v22.pdf') as doc:
        text=' '.join(doc[15].get_text().split())
        a,b=re.search(r'based on (\d+) SNPs, graph D based on (\d+)SNPs',text).groups()
    with pymupdf.open(root/'main.pdf') as doc:
        ref,=[r[0] for r in doc[27].get_images() if r[2:4]==(2096,1152)]
        rgb=np.array(Image.open(io.BytesIO(doc.extract_image(ref)['image'])).convert('RGB')).astype(int)
    return rows,lengths,rgb,int(a),int(b)


def measure(rgb,lengths,rows,panel,dx=0,scale=2.276,threshold=65,dy=0):
    x,y=PANELS[panel]
    results=[]
    for i,length in enumerate(lengths,1):
        mb=np.arange(round(length*scale))/scale
        mid=round(y+21.36*(i-1))+dy
        stripe=rgb[mid-2:mid+3,x+dx:x+dx+len(mb)]
        r,g,b=stripe.transpose(2,0,1)
        marked=((b-r>threshold)&(g-r>threshold*.45)).sum(0)>=3
        mask=np.zeros(len(mb),bool)
        for chrom,start,end,*_ in rows:
            if i==chrom:
                mask|=(mb>=start)&(mb<=end)
        results.append((mb,mask,marked))
    return results


def stats(tracks):
    _,m,b=map(np.concatenate,zip(*tracks))
    return np.array([m.sum(),b.sum(),(m&b).sum(),b[m].mean(),b[~m].mean(),m[b].mean()])


def long_marks(tracks,width):
    results=[]
    for mb,m,b in tracks:
        marks=np.zeros_like(b)
        for group in np.split(np.flatnonzero(b),np.where(np.diff(np.flatnonzero(b))>1)[0]+1):
            if len(group)>=width:
                marks[group]=True
        results.append((mb,m,marks))
    return results


def rotate(tracks,n=100000):
    rng=np.random.default_rng(954)
    hits=np.zeros(n,dtype=int)
    for _,m,b in tracks:
        if m.any():
            scores=[np.sum(np.roll(m,k)&b) for k in range(len(m))]
            hits+=rng.choice(scores,n)
    return hits


def main(root,out):
    rows,lengths,rgb,a,b=read(root)
    print('Mb from coordinates, printed Mb, cM, span fraction',round(sum(rows[:,2]-rows[:,1]),3),
          round(sum(rows[:,3]),3),round(sum(rows[:,4]),3),round(sum(rows[:,3])/sum(lengths),6))
    print('markers before after removed fraction',a,b,a-b,round(1-b/a,6))
    print('panel, masked columns, blue columns, overlap, blue inside, blue outside, masked fraction of blue')
    for key in PANELS:
        tracks=measure(rgb,lengths,rows,key)
        print(key,*np.round(stats(tracks),5))
    tracks=measure(rgb,lengths,rows,'Oase')
    cover=[]
    for chrom,start,end,*_ in rows:
        mb,_,blue=tracks[int(chrom)-1]
        mask=(mb>=start)&(mb<=end)
        cover.append(blue[mask].mean())
    print('per interval blue coverage',np.round(cover,4))
    hits=rotate(tracks)
    print('shift control n mean 95th max >=observed',len(hits),round(hits.mean(),3),np.quantile(hits,.95),hits.max(),sum(hits>=stats(tracks)[2]))
    values=np.array([stats(measure(rgb,lengths,rows,'Oase',dx,scale,t,dy))
                     for dx in [-2,0,2] for scale in [2.266,2.276,2.286]
                     for t in [40,65,95,120] for dy in [-2,0,2]])
    print('settings',len(values),'min',values.min(0).round(5),'max',values.max(0).round(5))
    print('minimum blue run in columns, baseline blue, overlap, share, range across settings')
    for width in [5,10,20,30,40,50]:
        r=stats(long_marks(tracks,width))
        v=[stats(long_marks(measure(rgb,lengths,rows,'Oase',dx,scale,t,dy),width))[-1]
           for dx in [-2,0,2] for scale in [2.266,2.276,2.286]
           for t in [40,65,95,120] for dy in [-2,0,2]]
        print(width,int(r[1]),int(r[2]),*np.round([r[-1],min(v),max(v)],4))
    plot(tracks,out)


def plot(tracks,out):
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(9,3.8))
    for j,k in enumerate([4,5,6,9,12]):
        mb,mask,blue=tracks[k-1]
        for offset,flag,color in [(-.14,mask,'#c45b29'),(.14,blue,'#126775')]:
            ax.broken_barh([(pos-.22,.44) for pos in mb[flag]],(j+offset-.11,.22),facecolor=color,lw=0,antialiased=False)
    ax.set(yticks=range(5),yticklabels=['4','5','6','9','12'],ylabel='Chromosome',xlabel='Position (Mb)',
           title='Seven masked regions (orange) and later map marks (teal)')
    ax.invert_yaxis()
    ax.spines[['right','top','left']].set_visible(False)
    fig.tight_layout()
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])
