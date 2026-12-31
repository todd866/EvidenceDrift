"""Replay the abstract screen and join manually reviewed outcome timing."""
import csv
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

base = Path(__file__)
ids = base.with_name('bib25.ids').read_text().splitlines()
assert len(ids) == len(set(ids)) == 338
with base.with_suffix('.tsv').open() as stream:
    ledger = list(csv.DictReader(stream,delimiter='\t'))
labels = {'PMC'+r['pmc']: r for r in ledger}
assert len(labels) == len(ledger)
counts = Counter()
for ident in ids:
    tree = ET.parse(Path(sys.argv[1])/(ident+'.xml'))
    abstract = ' '.join(''.join(t.itertext()) for t in tree.findall('./front/article-meta/abstract'))
    if not re.search(r'\b(?:AUC|AUROC|ROC|AUCs)\b|area under|receiver operating',abstract,re.I):
        continue
    row = labels.pop(ident)
    assert tree.findtext('.//article-id[@pub-id-type="doi"]') == '10.3389/fpsyt.2025.'+row['doi_suffix']
    language = bool(re.search(r'\bpredict\w*',abstract,re.I))
    counts[row['clock'],language] += 1
    print(ident,row['clock'],language,row['target'])
assert not labels
print(counts)

# Constructed witness, ascending score ranks. Never inferred patient data.
def wins(labels):
    return sum(sum(1-y for y in labels[:i]) for i,x in enumerate(labels) if x)

past = [0]*23+[1]*5+[0]+[1]*30+[0]*9
assert len(past)==68 and sum(past)==35 and wins(past)==835
assert round(wins(past)/(35*33),3)==.723
for events in range(1,68):
    later = [0]*(68-events)+[1]*events
    assert wins(later)==events*(68-events) and wins(later[::-1])==0
print('Historical AUC witness and 67 possible future totals checked')
