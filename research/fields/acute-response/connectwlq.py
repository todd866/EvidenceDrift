"""CONNECT and AtWoRC. Python standard library. No patient records."""
from decimal import Decimal as D
from hashlib import sha256
import json
from pathlib import Path
import sys
from urllib.request import urlopen
from xml.etree import ElementTree as ET

def get(url, name):
    if sys.argv[1:]:
        return (Path(sys.argv[1])/name).read_bytes()
    return urlopen(url, timeout=45).read()

def article(pmc, digest):
    name = f'PMC{pmc}.1'
    data = get(f'https://pmc-oa-opendata.s3.amazonaws.com/{name}/{name}.xml', name)
    assert sha256(data).hexdigest() == digest
    return ET.fromstring(data)

def flat(node):
    return ' '.join(' '.join(node.itertext()).split()).replace('−','-')

a = article(4839526,'5cc537947b0af18a0024c874a2cbb1e0918317d45ceee9ca9d61ca199d111e6f')
assert 'PMC5061887' in [r.get('{http://www.w3.org/1999/xlink}href')
    for r in a.iter('related-article') if r.get('related-article-type')=='correction-forward']
# Placebo replacements transcribed from DOI 10.1038/npp.2016.181
changes = {'Percentage Productivity Loss':D('-3.07'), 'Time Management':D('-12.78')}
rows = [[flat(c) for c in tr] for tr in list(a.iter('table-wrap'))[1].iter('tr')]
for label, corrected in changes.items():
    row, = [r for r in rows if label in r[0]]
    placebo = D(row[1].split('±')[0])
    for arm, i in [('vortioxetine',2),('duloxetine',5)]:
        active, contrast = [D(x.split('±')[0]) for x in row[i:i+2]]
        # Three independently rounded quantities, each within half a hundredth.
        assert abs(active-placebo-contrast) > D('.015')
        assert abs(active-corrected-contrast) <= D('.015')
        print(label,arm,active-placebo,active-corrected,contrast,row[i+2])
    if label=='Time Management':
        assert 'four WLQ scale scores and percentage of productivity loss' in flat(a)
        print('five-test Bonferroni',min(1,5*D(row[4])))

reg = json.loads(get('https://clinicaltrials.gov/api/v2/studies/NCT01564862','connect.json'))
protocol = reg['protocolSection']
assert protocol['statusModule']['lastUpdateSubmitDate']=='2015-02-04'
out = reg['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']
assert len(out)==15
for part in (protocol['outcomesModule'],out):
    assert all(term not in json.dumps(part).lower() for term in ('wlq','work limitations'))
for test, row in zip(('DSST','PDQ','CGI-I'),out):
    assert test in row['title']
    groups = {g['id']:g['title'] for g in row['groups']}
    diff, = [x for x in row['analyses'] if [groups[i] for i in x['groupIds']]==['Vortioxetine (Lu AA21004)','Placebo']]
    print(test,diff['pValue'])
b = article(6676443,'e1d54c86ca280282c3ba21c477f5349d9cd67c1526af7ef38dc76636808a94ed')
tables = list(b.iter('table-wrap'))
for i, phrase in [(1,'FAS 151 0.634'),(3,'Total (FAS) -0.172')]:
    assert phrase in flat(tables[i])
    print('AtWoRC table', i+1,phrase)
