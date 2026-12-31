"""Screen simple study tables for redundant counts. Candidates require human review."""
import csv
import hashlib
from itertools import combinations
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

QUERY = 'OPEN_ACCESS:Y AND IN_EPMC:Y AND TITLE:"meta-analysis" AND (TITLE:IVF OR TITLE:infertility OR TITLE:fertility OR TITLE:"embryo transfer" OR TITLE:"in vitro fertilization" OR TITLE:"assisted reproduction" OR TITLE:"ovarian stimulation" OR TITLE:"live birth" OR TITLE:"recurrent pregnancy loss") AND FIRST_PDATE:[2020-01-01 TO 2025-12-31]'
SIZE = re.compile(r'^(?:n|sample size|total|(?:total )?(?:(?:no\.?|number) of )?(?:study population|subjects|participants|women|patients|couples|cycles|cases))(?:\s*\(n\))?$',re.I)
PERSON = re.compile(r'\b(\d+(?:[ ,]\d{3})*)\s+(?:eligible |infertile |randomi[sz]ed |female |adult |oocyte donation )?(women|patients|participants|couples|subjects|cycles|men)\b',re.I)


def text(x):
    return ' '.join(''.join(x.itertext()).split())


def number(s):
    if re.fullmatch(r'[1-9]\d*|[1-9]\d{0,2}(?:,\d{3})+',s):
        return int(s.replace(',',''))


def inspect(tab, totals):
    head = tab.findall('.//thead/tr')
    rows = tab.findall('.//tbody/tr')
    if len(head)!=1 or len(rows)<3 or not all(len(r)==len(head[0]) for r in rows):
        return
    if any(c.get('colspan','1')!='1' or c.get('rowspan','1')!='1' for r in head+rows for c in r):
        return
    labels = [text(c) for c in head[0]]
    if not re.search(r'author|year|study|studies|reference|trial', ' '.join(labels),re.I):
        return
    columns = {i:[number(text(r[i])) for r in rows] for i in range(len(labels))}
    numeric = {i:v for i,v in columns.items() if None not in v and
               not re.search('year|date|age|duration|follow.up|reference|^no[.]?$',labels[i],re.I)}
    for i,x in numeric.items():
        if not SIZE.fullmatch(labels[i]):
            continue
        if len(totals)==1 and not labels[i].lower().startswith("cases"):
            yield ('abstract',labels[i],len(rows),0,next(iter(totals)),sum(x))
        for j,k in combinations(sorted(set(numeric)-{i}),2):
            sums = [a+b for a,b in zip(numeric[j],numeric[k])]
            good = sum(a==b for a,b in zip(x,sums))
            if good>=2 and 2*good>=len(rows):
                key = '|'.join(labels[z] for z in (i,j,k))
                for idx,(a,b) in enumerate(zip(x,sums),1):
                    yield ('row',key,len(rows),idx,a,b)


def screen(data):
    root = ET.fromstring(data)
    abstract = ' '.join(text(a) for a in root.findall('./front/article-meta/abstract'))
    totals = {number(m[1].replace(' ','')) for m in PERSON.finditer(abstract)}-{None}
    for index,tab in enumerate(root.findall('./body//table-wrap'),1):
        for row in inspect(tab,totals):
            yield index,*row


def main(folder,frame):
    if frame.suffix=='.json':
        data=json.loads(frame.read_bytes())
        ids = {r['pmcid']:None for r in data['resultList']['result']}
        if len(ids)!=data['hitCount'] or data['request']['queryString']!=QUERY:
            raise ValueError('incomplete or unexpected query')
    else:
        with frame.open() as f:
            ids = {r['pmcid']:r['sha256'] for r in csv.DictReader(f)}
    if len(ids)!=390:
        raise ValueError('snapshot size')
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow('pmcid sha256 table kind columns rows row reported reconstructed'.split())
    for key in sorted(ids):
        raw=(folder/(key+'.xml')).read_bytes()
        sha=hashlib.sha256(raw).hexdigest()
        if ids[key] and sha!=ids[key]:
            raise ValueError(key)
        hits=list(screen(raw))
        for hit in hits or [('', 'unassessed','','','','','')]:
            writer.writerow([key,sha,*hit])


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
