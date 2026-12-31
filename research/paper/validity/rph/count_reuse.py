"""Count documented uses without treating descendants as independent sources."""
from pathlib import Path
import csv
import html
import re
import subprocess
import sys


def origins(graph, node, path=()):
    if node in path:
        raise ValueError('cyclic derivation')
    if node not in graph:
        raise ValueError('missing provenance')
    if not graph[node]:
        return {node}
    return set().union(*(origins(graph, p, path+(node,)) for p in graph[node]))


def summarize(frame, reviews, source):
    ids = [r['openalex'] for r in reviews]
    if len(set(ids)) != len(ids) or set(ids) != set(frame) or source in ids:
        raise ValueError('invalid coverage')
    graph = {source: []}
    unresolved = 0
    for r in reviews:
        role, state = r['count_role'],r['review_state']
        if state in ('unresolved','bibliography') and role=='unknown':
            unresolved += 1
        elif state=='passage' and role in ('review_total','treated'):
            graph[r['openalex']] = [source]
        elif not (state=='passage' and role=='other'):
            raise ValueError('invalid review state')
    children = set(graph)-{source}
    roots = set().union(*(origins(graph,k) for k in children))
    return len(ids)-unresolved, len(children), len(children)+unresolved, len(roots)


def check_local(folder):
    raw = html.unescape((folder/'liu_springer').read_text())
    para = next(p for p in raw.split('</p>') if '468 Patientinnen' in p)
    if not all(token in para for token in ('TRUST','Reference 26','Liu')):
        raise ValueError('German article')
    if '10.3389/fendo.2024.1361358' not in (folder/'liu_aig').read_text():
        raise ValueError('bibliography')
    for key,page,words in [('W7239993664',43,['[13, 63]','etkisiz','kanıta']),
                           ('W7254683595',11,['Liu et al., 2024 [9]','статистически не улучшилось'])]:
        raw = subprocess.check_output(['pdftotext','-layout',str(folder/('liu_'+key)),'-'],
                                      text=True)
        text = re.sub(r'\s+',' ',raw.split('\f')[page-1])
        if '1361358' not in raw or not all(w in text for w in words):
            raise ValueError(key)


if __name__=='__main__':
    base = Path(__file__).parent
    with open(base/'lineage.csv') as f:
        frame = [r['openalex'] for r in csv.DictReader(f)]
    with open(base/'count_review.csv') as f:
        print(summarize(frame,list(csv.DictReader(f)),'W4400896644'))
    if len(sys.argv)>1:
        check_local(Path(sys.argv[1]))
