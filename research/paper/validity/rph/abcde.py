"""Trace review table links, scoring units and abstract/table domain labels."""
import json
import hashlib
import re
import subprocess
import sys
from itertools import combinations
from pathlib import Path
from xml.etree import ElementTree as ET
from forward import context

HASHES = {
    'Brazil.xml':'f2576ca9cec515e0ce62b59502f55e203297f26bb1638c047bf31e7f1390ca1f',
    'PMC11437753.xml':'df77660124c9995e634d96f63449133ad9d3fc58217ffb4309c156fb6cefdbfe',
    'Dutch.pdf':'26600dd7c6088731b28936f6cf4cda02b3742b6ddf24b91c2631435ff13ce02f',
}


def val(node):
    return ' '.join(''.join(node.itertext()).split())


def swaps(records):
    """Reciprocal year mismatches within first-author family. Triage only."""
    return [(a,b) for (a,s,x,y),(b,t,u,v) in combinations(records,2)
            if s and s==t and x!=y and x==v and y==u]


def year_links(d):
    refs={r.get('id'):r for r in d.findall('.//ref-list/ref')}
    records=[]
    for row in d.findall('.//table-wrap')[0].findall('.//tr'):
        for x in row[0].iter('xref'):
            ref=refs[x.get('rid')]
            if val(x)!=val(ref.find('label')).rstrip('.'):
                raise ValueError('label and target disagree')
            records.append((int(val(x)),val(ref.find('.//surname')),
                            int(val(row[1])[:4]),int(val(ref.find('.//year'))[:4])))
    if len(set(r[0] for r in records))!=len(records):
        raise ValueError('repeated reference')
    return records


def domain_check(d):
    abstract=val(d.find('.//abstract'))
    rows=d.findall('.//table-wrap')[3].findall('.//tr')
    checks=[]
    for i,name in enumerate(('airway','breathing','circulation','disability','exposure')):
        row=rows[i+3]
        if val(row[0])!='ABCDE'[i]:
            raise ValueError(name)
        count=int(val(row[1]).split()[0])
        if count!=sum(int(val(c).split()[0]) for c in row[2:5]):
            raise ValueError('subgroup mismatch')
        pct=float(re.search(name+r': ([\d.]+)%',abstract).group(1))
        printed=float(val(row[1]).split('(')[1].split(')')[0])
        # Half up to one decimal for the positive counts here.
        if (2000*count+64)//128!=round(10*printed):
            raise ValueError('table percentage')
        checks.append((name,pct,count,printed))
    return checks


def trace(folder):
    d=folder/'survey-forward'
    for name,h in HASHES.items():
        if hashlib.sha256((d/name).read_bytes()).hexdigest()!=h:
            raise ValueError(name)
    review=ET.parse(d/'PMC11437753.xml').getroot()
    original=ET.parse(d/'Brazil.xml')
    records=year_links(review)
    print('year links, differing years, swap candidates',len(records),
          sum(x!=y for _,_,x,y in records),swaps(records))
    t1,t2=review.findall('.//table-wrap')[:2]
    for t in (t1,t2):
        for row in t.findall('.//tr'):
            for x in row[0].iter('xref'):
                if val(x) in ('24','25'):
                    print(val(x),val(row[1]),val(row[2]),val(row[5])[:15])
    print('abstract vs Table 4',domain_check(original))
    checklist=json.loads((d/'checklist.json').read_text())['resultList']['result'][0]
    dutch=' '.join(subprocess.check_output(['pdftotext','-layout',str(d/'Dutch.pdf'),'-'],
                                           text=True).split())
    if checklist['id']!='34128087':
        raise ValueError('checklist id')
    for text,anchors in [
        (checklist['abstractText'],['80 patients','39 pre-intervention and 41 post-intervention']),
        (val(original.find('.//abstract')),['64 patients','average adherence rate of 34.1%']),
        (val(original.find('body')),['17.9% to 34.9%']),
        (val(review.find('body')),['18% to 84%']),
        (dutch,['Total group (n = 50)','83.5 (1.3)'])]:
        for anchor in anchors:
            if anchor not in text:
                raise ValueError(anchor)
    c=json.loads((folder/'survey_cites.json').read_text())
    ids=[r['id'] for r in c['citationList']['citation'] if r['source']=='MED']
    meta=json.loads((folder/'survey_meta.json').read_text())['resultList']['result']
    if len(c['citationList']['citation'])!=c['hitCount'] or sorted(ids)!=sorted(m['id'] for m in meta):
        raise ValueError('citation frame')
    links=[]
    for m in meta:
        if not m.get('pmcid'):
            continue
        path=d/(m['pmcid']+'.xml')
        if path.exists():
            root=ET.parse(path).getroot()
            if m['id'] not in [val(x) for x in root.iter('article-id') if x.get('pub-id-type')=='pmid']:
                raise ValueError(path)
            _,n=context(root,'24088362','10.1186/1749-7922-8-39','compliance to advanced trauma life support')
            links.append((m['id'],n))
    print('total, MED, retrieved, explicit body links',c['hitCount'],len(ids),len(links),
          sum(n>0 for _,n in links))


def claim_trace(folder):
    d=folder/'brazil-forward'
    frame=json.loads((d/'citations.json').read_text())
    ids=[r['id'] for r in frame['citationList']['citation']]
    meta=json.loads((d/'citing-ids.json').read_text())['resultList']['result']
    if len(set(ids))!=frame['hitCount'] or sorted(ids)!=sorted(m['id'] for m in meta):
        raise ValueError('second frame')
    checked=[]
    hits=[]
    for m in meta:
        path=d/(m.get('pmcid','')+'.xml')
        if not path.exists():
            continue
        root=ET.parse(path).getroot()
        if m['id'] not in [val(x) for x in root.iter('article-id') if x.get('pub-id-type')=='pmid']:
            raise ValueError(path)
        refs,n=context(root,'32724859','10.1136/tsaco-2020-000451',
                       'pediatric trauma primary survey performance')
        if not n:
            continue
        checked.append(m['id'])
        for node in root.findall('.//body//p')+root.findall('.//body//tr'):
            if any(set(x.get('rid','').split()) & set(refs.split()) for x in node.iter('xref')):
                if re.search(r'(?<!\d)(17[.,]2|59[.,]4|95[.,]3|28[.,]8|18[.,]8)(?!\d)',val(node)):
                    hits.append(m['id'])
    print('Brazil citations, explicit links, decimal hits',len(ids),len(checked),sorted(set(hits)))
    paper=ET.parse(d/'PMC11749939.xml')
    p=next(p for p in paper.findall('.//body//p') if 'improved mortality while undergoing less radiation' in val(p))
    refs={r.get('id'):[val(v) for v in r.iter('pub-id')] for r in paper.findall('.//ref-list/ref')}
    targets=[refs[x.get('rid')] for x in p.iter('xref') if val(x) in ('11','12')]
    if len(targets)!=2 or '32724859' not in targets[0] or '26778841' not in targets[1]:
        raise ValueError('unexpected support set')
    centers=json.loads((d/'centers.json').read_text())['resultList']['result'][0]
    if centers['id']!='26778841' or centers['doi'].lower() not in targets[1]:
        raise ValueError('wrong comparison')
    for s in ('31.4% vs. 17.6%', '2.2% vs. 2.1%', 'p=0.37','no difference in patient outcomes'):
        if s not in centers['abstractText']:
            raise ValueError(s)
    table=ET.parse(folder/'survey-forward/Brazil.xml').findall('.//table-wrap')[2]
    if not any([val(x) for x in row][:5]==['Death','0','0','0','0'] for row in table.findall('.//tr')):
        raise ValueError('death row')
    if 'this protocol has not yet been validated' not in val(paper.find('body')):
        raise ValueError('validation wording')
    print('source anchors verified', [r[-1] for r in targets])


if __name__=='__main__':
    trace(Path(sys.argv[1]))
    claim_trace(Path(sys.argv[1]))
