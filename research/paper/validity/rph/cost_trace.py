"""Locate explicit cost amounts in article bodies and check local reference linkage."""
import csv
import hashlib
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from cost_trace_fetch import discover

TARGET='10.1093/hropen/hoad007'
TITLE='financial costs of assisted reproductive technology for patients in low'
HIGH=re.compile(r'(?<!\d)18[ ,.]?59[23](?!\d)')
LOW=re.compile(r'(?<!\d)2[ ,.]?109(?!\d)')


def text(node):
    return ' '.join(''.join(node.itertext()).split())


def range_link(doc, body, refs):
    labels={}
    for ref in doc.iter('ref'):
        label=(ref.findtext('label') or '').strip().rstrip('.')
        if label.isdecimal():
            labels.setdefault(int(label),[]).append(ref.get('id'))
    for parent in body.iter():
        for x,y in zip(parent,list(parent)[1:]):
            if not all(z.tag=='xref' and z.get('ref-type')=='bibr'
                       and text(z).isdecimal() for z in (x,y)):
                continue
            if (x.tail or '').strip() not in ('–','—','-'):
                continue
            a,b=int(text(x)),int(text(y))
            if labels.get(a)!=[x.get('rid')] or labels.get(b)!=[y.get('rid')]:
                continue
            if not 1 < b-a <= len(labels):
                continue
            if all(len(labels.get(n,[]))==1 for n in range(a+1,b)) and any(
                    labels[n][0] in refs for n in range(a+1,b)):
                return True
    return False


def inspect(doc):
    refs={r.get('id') for r in doc.iter('ref') if TARGET in text(r).lower()
          or TITLE in text(r).lower() or '36959890' in text(r)}
    refs.discard(None)
    body=doc.find('body')
    if body is None:
        return ('missing_body',len(refs),'','','','','')
    def linked(node):
        return any(refs.intersection(x.get('rid','').split()) for x in node.iter('xref'))
    s=text(body)
    paras=[p for p in body.iter('p') if HIGH.search(text(p)) and linked(p)]
    return ('body',len(refs),int(linked(body)),int(not linked(body) and range_link(doc,body,refs)),int(bool(HIGH.search(s))),
            len(paras),sum(bool(LOW.search(text(p))) for p in paras))


def scan(root,works):
    for wid,(doi,pmc) in sorted(works.items()):
        f=root/('PMC'+pmc+'.xml')
        if not pmc or not f.exists():
            yield [wid,doi,pmc,'','no_xml' if pmc else 'no_pmc']+['']*6
            continue
        raw=f.read_bytes()
        doc=ET.fromstring(raw)
        ids={text(n).lower() for n in doc.findall('.//article-id')}
        if doi and doi not in ids:
            raise ValueError((wid,doi,ids))
        yield [wid,doi,pmc,hashlib.sha256(raw).hexdigest(),*inspect(doc)]


def snapshot(root):
    path=Path(__file__).with_name('cost_trace.csv')
    with path.open() as f:
        rows=list(csv.DictReader(f))
    works={r['work']:(r['doi'],r['pmc'] if r['sha256'] else '') for r in rows}
    for r in rows:
        if r['sha256']:
            raw=(root/('PMC'+r['pmc']+'.xml')).read_bytes()
            if hashlib.sha256(raw).hexdigest()!=r['sha256']:
                raise ValueError('source drift')
            if list(map(str,inspect(ET.fromstring(raw)))) != list(r.values())[4:]:
                raise ValueError('context drift')
    if len(works)!=len(rows):
        raise ValueError('duplicate ID')
    print('checked',len(rows),sum(bool(r['sha256']) for r in rows))


if __name__=='__main__':
    root=Path(sys.argv[1])
    if '--verify' in sys.argv:
        snapshot(root)
    else:
        w=csv.writer(sys.stdout,lineterminator='\n')
        w.writerow('work doi pmc sha256 status refs linked_body range_only amount_body linked_amount linked_range'.split())
        w.writerows(scan(root,discover(root)))
