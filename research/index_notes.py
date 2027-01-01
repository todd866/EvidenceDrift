"""Catalog explicit links. A mention is not an adverse finding."""
from pathlib import Path
import ast, hashlib, json, re
base=Path(__file__).parent
notes=[]
for p in sorted(base.rglob('*')):
    if p.suffix=='.py':
        ast.parse(p.read_text(),filename=str(p))
    if p.suffix!='.md' or p.parent==base:continue
    s=p.read_text()
    title=s.splitlines()[0].lstrip('# ').strip()
    assert title and 'open for review' in s[:1000],p
    ids=set()
    for url in re.findall(r'\]\((https?://(?:[^()\s]|\([^()\s]*\))+)',s):
        for prefix,pat in [('doi',r'https?://(?:dx\.)?doi\.org/(10\.\d{4,9}/[^?#]+)'),
                           ('pmid',r'https?://pubmed\.ncbi\.nlm\.nih\.gov/(\d+)'),
                           ('pmc',r'https?://(?:pmc|www)\.ncbi\.nlm\.nih\.gov/(?:pmc/)?articles/(PMC\d+)'),
                           ('nct',r'https?://clinicaltrials\.gov/(?:study|ct2/show)/(NCT\d{8})')]:
            match=re.match(pat,url,re.I)
            if match:ids.add(prefix+':'+match[1].lower().rstrip('/'))
    notes.append(dict(path=p.relative_to(base).as_posix(),title=title,
                      review='open',relation='mentions',sources=sorted(ids),
                      sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
assert len(notes)==len(set(n['path'] for n in notes))
(base/'index.json').write_text(json.dumps(dict(version=1,notes=notes),indent=2,ensure_ascii=False)+'\n')
out=['# Working notes','', 'These include plans, corrections, negative checks and unresolved questions. [How to read them](README.md)']
last=None
for n in notes:
    folder=str(Path(n['path']).parent)
    if folder!=last:out.extend(['','## '+folder,''])
    last=folder
    out.append('* ['+n['title'].replace('[','(').replace(']',')')+']('+n['path']+')')
(base/'CATALOG.md').write_text('\n'.join(out)+'\n')
print(len(notes),'notes,',sum(bool(n['sources']) for n in notes),'with identifiers,',len({i for n in notes for i in n['sources']}),'unique identifier strings')
