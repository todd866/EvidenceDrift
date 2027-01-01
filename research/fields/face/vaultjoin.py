from pathlib import Path
import re
import pymupdf
from pyliftover import LiftOver

def extract(root):
    lift=LiftOver(str(root/'chain.gz'))
    with pymupdf.open(root/'sk2.pdf') as doc:
        text=' '.join(' '.join(doc[i].get_text().split()) for i in [12,13])
    density=[]
    for chrom,pos,name,rs in re.findall(r'\b(\d+) (\d{5,9}) (\d+[pq]\S+ .{1,62}?) *(rs\d+)',text):
        c='chr'+chrom
        hits=lift.convert_coordinate(c,int(pos)-1)
        assert len(hits)==1,rs
        (ch,new,strand,_),=hits
        assert ch==c
        density.append((chrom,new+1,rs))
    with pymupdf.open(root/'vault.pdf') as doc:
        text=' '.join(doc[8].get_text().split())
    shape=[(chrom,int(pos),rs,seg,repl) for rs,chrom,pos,seg,repl in re.findall(
        r'(rs\d+) (\d+) (\d+) [ACGT] [ACGT] \S+ \d+ (\d+) \S+ \S+ (TRUE|FALSE)',text)]
    return density,shape

from hashlib import sha256
import sys
pins={'sk2.pdf':'1c8fa6cf2166d9d2294307055cf82bee09b7fb603cdac35129a4c4e6d88347f9',
      'chain.gz':'3830230bea2d5850e61b088edb25ec667eeb08df555a53ec3ac25c2a3542302d',
      'vault.pdf':'78745abf34783c896d58558d364ba5557576a974270f0e9031fb6f649592a349'}

def nearest(density,chrom,pos):
    return min(((abs(pos-y),marker) for c,y,marker in density if c==chrom),
               default=(float('inf'),'-'))

def run(root):
    for name,pin in pins.items():
        assert sha256((root/name).read_bytes()).hexdigest()==pin
    d,s=extract(root)
    assert len(d)==len(set(r for c,y,r in d))==78 and len(s)==30
    # Independent GRCh38 position lookup via Ensembl REST /variation/human/{rsID}.
    controls={'rs6965195':('7',121233384),'rs11759873':('6',133320335),
              'rs72856781':('17',70064310),'rs1963689':('6',127104485)}
    assert all((c,y,r) in d for r,(c,y) in controls.items())
    with pymupdf.open(root/'sk2.pdf') as doc:
        table=' '.join(' '.join(doc[i].get_text().split()) for i in [12,13])
    ids=[int(p.split()[6]) for p in re.split(r'rs\d+[*#]*',table) [1:]
         if re.match(r'^ [ACGT] ',p)]
    assert len(ids)==78 and set(ids)==set(range(1,60))
    rep=Path(__file__).with_name('replication.txt')
    assert sha256(rep.read_bytes()).hexdigest()=='9757052f148cef64737ab7961d6fa81eeee82e036805937bae4751cd6967287e'
    regions={r:(int(seg),list(map(int,re.findall(r'\d+',stars)))) for r,seg,stars in
             re.findall(r'^(rs\d+) (\d+) \[.*?\] \[(.*?)\]',rep.read_text(),re.M)}
    assert len(regions)==30
    print('density rows groups vault leads identical IDs',len(d),len(set(ids)),len(s),
          len(set(x[2] for x in d)&set(x[2] for x in s)))
    spacing=min(b-a for c,a,*_ in s for q,b,*_ in s if c==q and a<b)
    print("minimum within-chromosome spacing of shape leads",spacing)
    stats=[]
    print('shape lead, closest density marker within 1Mb or ALX1/HMGA2 follow-up, bp, peak segment, repeated segments')
    for c,x,r,seg,repl in s:
        delta,rs=nearest(d,c,x)
        top,stars=regions[r]
        assert top==int(seg) and bool(stars)==(repl=='TRUE')
        stats.append((delta,int(bool(stars)),int(top in stars),int(top!=1),int(top!=1 and top in stars)))
        if delta<=10**6 or r in ('rs11609649','rs151174669'):
            print(r,rs,delta,seg,stars)
    print('radius_bp n repeated_any repeated_peak local_peak repeated_local_peak')
    for width in (10000,50000,100000,250000,500000,1000000,float('inf')):
        a=[row[1:] for row in stats if row[0]<=width]
        print(width,len(a),*map(sum,zip(*a)))
    print('nearest count at offsets: radius, observed, min median max of 82 common shifts 1 to 5 Mb by 100 kb both directions')
    for width in (50000,100000,250000,500000):
        def count(shift):
            return sum(nearest(d,c,x+shift)[0]<=width for c,x,*_ in s)
        vals=sorted(count(i*sign*100000) for i in range(10,51) for sign in (-1,1))
        print(width,count(0),vals[0],(vals[40]+vals[41])/2,vals[-1])
if __name__=='__main__':
    run(Path(sys.argv[1]))
