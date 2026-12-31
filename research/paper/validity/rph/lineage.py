"""Separate indexed links, verified citation uses and changes to guidance."""
import csv
import hashlib
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from comparator import audit
from septum import check

# Human readings of the citing paragraphs. Require the actual reference link.
USES = {
    '10.1186/s12958-025-01472-2': ('PMC12560436','meta-analysis of RCTs','mixed_design_called_RCTs'),
    '10.1186/s12884-025-07511-5': ('PMC12004846','support our results','extends_to_transfer_timing'),
    '10.52054/fvvo.2026.429': ('PMC13575362','selective','context'),
}
GUIDE = '10.1055/a-2996-2086'


def linked(root, target):
    def text(el):
        return ' '.join(''.join(el.itertext()).split())
    refs = {r.get('id') for r in root.iter('ref') if target in text(r) and r.get('id')}
    return [text(p) for p in root.findall('.//body//p')
            if any(refs.intersection(x.get('rid','').split())
                   for x in p.iter('xref') if x.get('ref-type')=='bibr')]


def compare(before, after):
    # tuple of registry, population, action, consensus rank
    if before[:2] != after[:2]:
        raise ValueError('different guideline or target population')
    return before[2] != after[2], after[3] - before[3]


def trace(folder):
    data = json.loads((folder/'liuseptforward.json').read_bytes())
    ids = {r['id'].split('/')[-1] for r in data['results']}
    check(len(ids)==len(data['results'])==data['meta']['count'], 'incomplete citation frame')
    found = set()
    for work in sorted(data['results'], key=lambda w:w['id']):
        doi = (work['doi'] or '').removeprefix('https://doi.org/').lower()
        location, role, count, sha = '', 'indexed_only', '', ''
        if doi in USES:
            location, marker, role = USES[doi]
            raw = (folder/(location+'.xml')).read_bytes()
            sha = hashlib.sha256(raw).hexdigest()
            root = ET.fromstring(raw)
            check(root.findtext(".//article-id[@pub-id-type='doi']").lower()==doi,doi)
            passages = linked(root,'10.3389/fendo.2024.1361358')
            check(any(marker in p for p in passages),doi)
            count = len(passages)
            found.add(doi)
        if doi == GUIDE:
            location,role = 'AWMF 015-050 German v2 p76 ref112','manual_total_as_treated'
            found.add(doi)
        yield work['id'].split('/')[-1],doi,location,role,count,sha
    check(found==set(USES)|{GUIDE},'missing reviewed work')


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    rows = list(trace(folder))
    studies = dict(audit(folder))['published']
    total = sum(sum(s.counts[1::2]) for s in studies)
    check(468 > total == 354,'incompatible plotted population')
    with open(Path(__file__).with_name('guideline_versions.csv')) as f:
        versions = [(r['registry'],r['population'],r['action'],len(r['consensus']))
                    for r in csv.DictReader(f)]
    check(compare(*versions)==(False,1),'recheck recommendation comparison')
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow('openalex doi source use linked_paragraphs xml_sha256'.split())
    writer.writerows(rows)
