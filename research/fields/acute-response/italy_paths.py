"""Screen the frozen Europe PMC citing list. No full texts written to disk."""
from urllib.request import urlopen
from urllib.error import HTTPError
from xml.etree import ElementTree as ET
from pathlib import Path
from hashlib import sha256
import re,sys

def clean(e):return ' '.join(''.join(e.itertext()).split())

def fetch(id):
    return urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/{id}.1/{id}.1.xml',timeout=15).read()

def screen():
    for line in Path(__file__).with_name('italy_citing.tsv').read_text().splitlines()[1:]:
        pmid,pmc=line.split()
        if pmc=='-':continue
        try:raw=fetch(pmc)
        except HTTPError as e:
            print(pmc,e.code);continue
        root=ET.fromstring(raw)
        ids={e.get('id') for e in root.findall('.//ref') if
             re.search(r'31164841|10\.3389/fpsyt\.2019\.00316|italian results of the eunomia',clean(e),re.I)}
        numbers={re.match(r'\[?(\d+)',clean(e))[1] for e in root.findall('.//ref')
                 if e.get('id') in ids and re.match(r'\[?(\d+)',clean(e))}
        hits=[]
        for e in root.findall('.//tr')+root.findall('.//body//p'):
            ranges=re.findall(r'>([0-9]+)</xref>\s*[–−-]\s*<xref[^>]*>([0-9]+)</xref>',ET.tostring(e,encoding='unicode'))
            within=any(int(a)<int(k)<int(b) for a,b in ranges for k in numbers)
            if within or any(ids.intersection(x.get('rid','').split()) for x in e.findall('.//xref')):
                hits.append(clean(e))
        print(pmc,len(ids),len(hits),sha256(raw).hexdigest(),flush=True)
        if '--contexts' in sys.argv:
            for h in hits: print(' ',h)
if __name__=='__main__':screen()
