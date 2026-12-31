"""Contrast the two trial populations with the WHO guideline calculations."""
import sys
import csv
import math
import re
import hashlib
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from annex_screen import fetch, scan
from who_version import pages, source, check

HASH='244e7ee297a8a27555fe094532e35ed1ea430469b2d2d40074483a3dcdfc2e49'
URL='https://pmc-oa-opendata.s3.amazonaws.com/PMC8058590.1/PMC8058590.1.xml'
ENDPOINTS=[('Live birth',82,1,300),('Clinical pregnancy',82,4,500),
           ('Pregnancy loss',83,1,300),('Preterm birth',83,4,100)]


def estimate(a,b,c,d):
    rr=(a/b)/(c/d)
    w=1.96*math.sqrt(1/a-1/b+1/c-1/d)
    return rr,rr*math.exp(-w),rr*math.exp(w)


def tables(root):
    path=root/'rikken.xml'
    data=path.read_bytes() if path.exists() else urllib.request.urlopen(URL,timeout=50).read()
    check(hashlib.sha256(data).hexdigest()==HASH,'trial changed')
    if not path.exists():
        path.write_bytes(data)
    tabs=list(ET.fromstring(data).iter('table-wrap'))
    for idx,kind in [(2,'intention-to-treat'),(4,'per-protocol')]:
        t=tabs[idx]
        check(kind in ''.join(t.itertext()),'analysis changed')
        rows=[[' '.join(''.join(x.itertext()).split()) for x in row] for row in t.iter('tr')]
        b,d=[int(re.search(r'n = (\d+)',v)[1]) for v in rows[0][1:3]]
        yield {r[0].rstrip('*'):(int(r[1].split()[0]),b,int(r[2].split()[0]),d)
               for r in rows[1:] if r[1] and r[2]}


def main(root):
    itt,pp=tables(root)
    annex=fetch(root,'D')
    guide=pages(source(root,'irisguide.pdf'))
    check(any('249 more, [from 90 fewer to' in page and '1000 more]' in page
              for page in guide),'main text changed')
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('endpoint population surgery_events surgery_total control_events control_total rr low high matches_annex_triple observed_difference_per1000'.split())
    for label,page,num,base in ENDPOINTS:
        values=tuple(float(row[3]) for row in scan(annex[page])
                     if row[0]==num and row[4]==str(base))
        check(len(values)==3,(label,values))
        for kind,data in [('ITT',itt),('PP',pp)]:
            a,b,c,d=data[label]
            stats=tuple(round(x,2) for x in estimate(a,b,c,d))
            w.writerow([label,kind,a,b,c,d,*stats,int(stats==values),round(1000*(a/b-c/d),2)])


if __name__=='__main__':
    main(Path(sys.argv[1]))
