"""Audit time coverage in two published records without linking individuals."""
import hashlib
import itertools
import re
import sys
from pathlib import Path
import openpyxl
import pymupdf

HASHES = ('35ad06750f085b628330c06787da8562ac6dc67b3f4f3e91578efda54d5ecf48',
          '36502c78fbf0968fd7164f7f2b175c2a87503a00ca961b652e0e02ece9c6bd22')
SHORE = {'Matjes River','Gr. Brak Riv. Cave','Cape St Francis','Hartenbos'}
LIMITS = (713680,716000,716230,717320)


def span(s,scale=1):
    a,b = sorted(round(float(v)*scale) for v in re.findall(r'\d+(?:\.\d+)?',s))
    return a,b


def read(pdf,xlsx):
    for path,digest in zip((pdf,xlsx),HASHES):
        if hashlib.sha256(Path(path).read_bytes()).hexdigest()!=digest:
            raise ValueError('Check source version')
    with pymupdf.open(pdf) as paper:
        lines=paper[4].get_text().split('2SE± (%)\n')[1].split('Mean value for')[0].splitlines()
    beads=[]
    for i in range(0,len(lines),8):
        name,site,layer,date,phase,ratio,err,_=lines[i:i+8]
        if name.endswith('replicate'):
            continue
        beads.append((site+' '+layer,span(date,1000),phase,int(ratio[2:]),int(err[2:])))
    book=openpyxl.load_workbook(xlsx,read_only=True,data_only=True)
    genomes=[(span(v[4]),re.sub(r' \d+$','',v[0].strip()) in SHORE,v[18]=='Yes')
             for v in list(book.worksheets[1].values)[2:30]]
    book.close()
    if (len(beads),len(genomes))!=(27,28):
        raise ValueError('Source layout')
    return beads,genomes


def intersect(*ranges):
    a,b=max(x for x,y in ranges),min(y for x,y in ranges)
    return (a,b) if a<=b else None


def union(ranges):
    merged=[]
    for a,b in sorted(set(ranges)):
        if merged and merged[-1][1]>=a:
            merged[-1]=(merged[-1][0],max(b,merged[-1][1]))
        else:
            merged.append((a,b))
    return merged


def common(beads,genomes):
    shores,others=([s for s,c,d in genomes if c==k] for k in (True,False))
    return union(x for a,b,(_,t,*_) in itertools.product(shores,others,beads)
                 if (x:=intersect(a,b,t)) is not None)


if __name__=='__main__':
    beads,g=read(*sys.argv[1:])
    for layer in dict.fromkeys(r[0] for r in beads):
        block=[r for r in beads if r[0]==layer]
        print(layer,block[0][1],len(block),*[sum(r[3]>l for r in block) for l in LIMITS])
    for l in LIMITS:
        group=[r for r in beads if r[3]>l]
        intervals=union(r[1] for r in group)
        print(l,'n, n after subtracting 2SE, contexts, years spanned by intervals',
              len(group),sum(r[3]-r[4]>l for r in beads),len(set(r[0] for r in group)),
              sum(b-a for a,b in intervals),intervals)
        print('phases left after worst single context loss',
              min(len({r[2] for r in group if r[0]!=k}) for k in {r[0] for r in group}))
    for shift in (0,200,400,600):
        shifted=[((a-shift*c,b-shift*c),c,d) for (a,b),c,d in g]
        for label,gg in [('all',shifted),('diploid',[r for r in shifted if r[2]])]:
            print('shore younger by',shift,label,
                  *[common(sub,gg) for sub in (beads,[r for r in beads if r[0]!='Melikane 2'],
                                              [r for r in beads if r[3]>LIMITS[-1]])])
    for label,gg in [('all',g),('diploid',[r for r in g if r[2]])]:
        for layer in dict.fromkeys(r[0] for r in beads):
            t=next(r[1] for r in beads if r[0]==layer)
            gap=min(max(0,max(t[0],a[0],b[0])-min(t[1],a[1],b[1]))
                    for a,c,_ in gg for b,k,_ in gg if c and not k)
            print('minimum spread',label,layer,gap)
