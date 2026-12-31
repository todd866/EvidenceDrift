"""Frozen frame, adjacent expression scan. No patient-level inputs."""
import json
import re
import sys
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
from outside import get

N=r'(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)'
COUNT=rf'(?P<k>{N})(?:\s*/\s*|\s+of\s+)(?P<n>{N})'
RATE=r'(?P<p>[0-9]{1,3}(?:[.·][0-9]+)?)\s*%'
LINK=r'(?:\s+(?:patients|participants|subjects|people|women|children|individuals))?\s*[\[(]\s*'
PATTERNS=[re.compile(r'(?<![\w.,/<>≥≤+-])'+a+LINK+b+r'(?=\s*[]),;:]|\s|$)',re.I)
          for a,b in [(COUNT,RATE),(RATE,COUNT)]]


def verdict(k,n,p):
    scale=10**len(p.partition('.')[2])
    value=int(p.replace('.',''))
    if n<=0 or not 0<=k<=n or not 0<=value<=100*scale:
        return 'invalid'
    err=abs(100*k*scale-n*value)
    if 2*err<=n:
        return 'fits'
    return 'large' if err>=n*scale else 'small'


def scan(s):
    matches=[]
    for pattern in PATTERNS:
        for m in pattern.finditer(s):
            k,n=(int(m[g].replace(',','')) for g in ('k','n'))
            p=m['p'].replace('·','.')
            matches.append([m.start(),k,n,p,verdict(k,n,p)])
    return sorted(matches)


def collect(root):
    ids=json.loads((root/'ids.json').read_text())
    if len(ids)!=4075 or len(set(ids))!=4075:
        raise ValueError('frame changed')
    out={}
    for start in range(0,len(ids),150):
        batch=ids[start:start+150]
        f=root/f'rates{start}.json'
        if not f.exists():
            xml=ET.fromstring(get('efetch',id=','.join(batch),retmode='xml'))
            texts={r.findtext('PMID'):' '.join(' '.join(''.join(t.itertext()) for t in
                   r.findall('Article/Abstract/AbstractText')).split())
                   for r in xml.findall('PubmedArticle/MedlineCitation')}
            if sorted(texts)!=sorted(batch):
                raise ValueError('unmatched ids')
            f.with_suffix('.part').write_text(json.dumps(texts))
            f.with_suffix('.part').replace(f)
        d=json.loads(f.read_text())
        if sorted(d)!=sorted(batch):
            raise ValueError('wrong batch')
        out.update(d)
        print(len(out),flush=True)
    return out


def summary(texts):
    rows={p:scan(s) for p,s in texts.items()}
    for label in ('fits','small','large','invalid','any','flag'):
        counts=[sum(label=='any' or r[-1]==label or label=='flag' and r[-1]!='fits'
                    for r in group) for group in rows.values()]
        print(label,sum(counts),sum(v>0 for v in counts))
    print('empty',sum(not s for s in texts.values()))
    return dict(digest=sha256(json.dumps(texts,sort_keys=True).encode()).hexdigest(),
                ids=sorted(rows),hits={p:v for p,v in rows.items() if v})


if __name__=='__main__':
    root=Path(sys.argv[1])
    result=summary(collect(root))
    if len(sys.argv)>2:
        if result!=json.loads(Path(sys.argv[2]).read_text()):
            raise ValueError('recheck source drift')
    else:
        (root/'adjacent.json').write_text(json.dumps(result,sort_keys=True))
