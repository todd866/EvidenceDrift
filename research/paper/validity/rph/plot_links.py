"""Track the same four counts across labelled forest plots. Control arm first."""
from hashlib import sha256
from pathlib import Path
import math, sys
import xml.etree.ElementTree as ET
from horizon_pool import pool
from pool_units import audit, text

# Manual transcription of the upper (randomised) panels, plus donor rows below.
F3={'STAR':(143,313,137,274),'O19':(65,111,45,80),
    'S13':(56,83,61,72),'Y21':(369,594,382,576)}
F4={'F13':(56,86,54,86),'STAR':(20,48,38,55),
    'Y21':(384,594,393,576),'Pilot':(143,313,137,274)}
DONOR={'birth':(59,103,210,294),'ongoing':(65,103,230,294)}


def match(rows, references):
    """Keep all candidates. A numerical match alone cannot resolve trial identity."""
    return {k:sorted(key for key,v in references.items() if v==row)
            for k,row in rows.items()}


def mh(rows):
    # Mantel-Haenszel RR and Greenland-Robins log variance
    u=v=w=0
    for c,n,a,m in rows:
        if not (0<=c<=n and 0<=a<=m and n*m>0):
            raise ValueError('invalid counts')
        u+=a*n/(m+n)
        v+=c*m/(m+n)
        w+=((a+c)*n*m-a*c*(n+m))/(m+n)**2
    if u*v==0:
        raise ValueError('undefined log ratio')
    return math.log(u/v),w/(u*v)


def summary(mu,var):
    if var<=0:
        raise ValueError('degenerate')
    se=math.sqrt(var)
    return tuple(round(math.exp(mu+k*se),5) for k in (0,-1.96,1.96))+(round(math.erfc(abs(mu)/(2*se*se)**.5),5),)


def verify(root):
    import pymupdf
    def load(file,digest):
        data=(root/file).read_bytes()
        if sha256(data).hexdigest()!=digest:
            raise ValueError(file)
        return data
    load('plot3.jpg','3927b1b3e63be85d9b413daf2044ab5d7f9b79982da46f32a8192d1ac398eb8d')
    load('plot4.jpg','c582973bef4879e98d95bd70a3f30147ba48ebf0578c2ffb6e78a3cb21ce005e')
    pilot=ET.fromstring(load('pilot12.xml','c9dc19ead6c78a04d41f8bc077f53107fa0470b9b89bdf7c2a5e844999a649c9'))
    if '38 (69.1) 20 (41.7)' not in text(list(pilot.iter('table-wrap'))[2]):
        raise ValueError('pilot')
    with pymupdf.open(stream=load('star19.pdf','b1c9dfdb5ddc2fd8b7d764912bdcd8388e02ada99bd75a25313fd771433c0a6e'),filetype='pdf') as doc:
        if not all(s in doc[0].get_text() for s in ('137/274','143/313')):
            raise ValueError('STAR')
    rows,delivery,_=audit(root)
    if delivery!=DONOR['birth'] or rows[0]!=DONOR['ongoing']:
        raise ValueError('donor')
    return match(F4,{'STAR':(143,313,137,274),'Pilot':(20,48,38,55)})


if __name__=='__main__':
    print(verify(Path(sys.argv[1])))
    for fig in (F3,F4):
        print('MH',summary(*mh(fig.values())), 'DL',summary(*pool(list(fig.values()))[:2]))
        for key in fig:
            print(key,summary(*mh([v for k,v in fig.items() if k!=key])))


def classify(row):
    return tuple(field for field in ('source','endpoint')
                 if row['printed_'+field]!=row['matched_'+field])


def ledger():
    import csv
    with Path(__file__).with_suffix('.csv').open() as f:
        for row in csv.DictReader(f):
            counts=tuple(int(row[arm+'_'+k]) for arm in ('control','test') for k in ('events','total'))
            yield row,counts,classify(row)
