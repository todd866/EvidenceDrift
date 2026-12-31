"""Match trial arms to DailyMed v33 Table 6. Supply a directory of the pinned public sources."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
import pandas as pd
from verify import check

root = Path(sys.argv[1])
def pinned(name, digest):
    data = (root/name).read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(name)
    return data

check(root/'trials.dta')
data = pd.read_stata(root/'trials.dta')
drug = data[data.drug == 'levomilnacipran']
assert len(drug) == 5 and drug.tparent.sum() == 5
assert set(drug.loc[drug.fda_pos_neg=='negative','trial_num']) == {'LVM-MD-02'}
label = ET.fromstring(pinned('levlabel.xml','f090e2ee0ac687426ddebddbc9336e2358a82180146336cd6f150b8db08bc689'))
assert label.find('{*}versionNumber').get('value') == '33'
def content(x):
    return ' '.join(' '.join(x.itertext()).split())
assert 'Sheehan Disability Scale (SDS) functional impairment total score' in content(label)
table, = [t for t in label.findall('.//{*}table') if '-14.8' in content(t)]
rows = [[content(c) for c in row] for row in table.findall('.//{*}tr')]
signatures = {}
for row in rows[1:-1]:
    if row[0]:
        study = row[0].split(' (')[0]
        values = []
    values.append(float(row[3].split()[0]))
    if row[1] == 'Placebo':
        signatures[tuple(values[-1:] + values[:-1])] = study
assert len(signatures) == 3
files = {
    '00969709':'6f5ee403ce4d07c3c881de4339ae6d5364e88e71cbaaf942a626b179c13d967f',
    '01377194':'dce42c2dc559e9966a6c8b2f6357d9e98106ed50adefdda0261733ab975df645',
    '00969150':'c94fea3ceed44bccdeb28e5e93b36f520a281f321f4edef227078d9cd08bb968',
    '01034462':'074b7e79869a8fc37a62bb00d00331390bfd2b24c53370cd4a7872ca04c94578',
}
matched = {}
for key,h in files.items():
    rec = json.loads(pinned('NCT'+key+'.json', h))
    trial = rec['protocolSection']['identificationModule']['orgStudyIdInfo']['id']
    assert trial in set(drug.trial_num)
    mood, role = rec['resultsSection']['outcomeMeasuresModule']['outcomeMeasures'][:2]
    assert 'Montgomery' in mood['title'] and 'Sheehan' in role['title']
    assert mood['denoms'] == role['denoms']
    ns = [int(c['value']) for c in role['denoms'][0]['counts']]
    def means(m):
        vals = m['classes'][0]['categories'][0]['measurements']
        assert [v['groupId'] for v in vals] == [g['id'] for g in m['groups']]
        assert m['groups'][0]['title']=='Placebo'
        return tuple(float(v['value']) for v in vals)
    matched[trial] = signatures.get(means(mood))
    print(trial, matched[trial], ns, means(mood), means(role))
    for g,a,b in zip(role['groups'][1:], mood['analyses'], role['analyses'], strict=True):
        assert b['groupIds']==[role['groups'][0]['id'],g['id']]
        if trial == 'LVM-MD-03':
            # The registry links the primary contrast to placebo alone.
            assert a['groupIds']==['OG000'] and a['paramValue']=='-3.095'
            print('MADRS group link incomplete',a['groupIds'])
        else:
            assert a['groupIds']==b['groupIds']
        print(g['title'], a['pValue'], b['pValue'])
    if trial == 'LVM-MD-03':
        pinned('jcp-34-47-g002.jpg','9d4348545b3c12f60a61a4df0727631de48b8f24ccfd472e71bb9b4d043d6a89')
        # Table 2, manually read placebo then drug. MMRM observed week eight.
        assert means(role) == (-5.4,-8.0) and b['paramValue']=='-2.632'
        assert ns == [214,215]
        for tag,counts in [('baseline',[204,203]),('LOCF',[190,181]),('week8',[162,150])]:
            print(tag,sum(counts),'registry minus table',sum(ns)-sum(counts))
assert matched == {'LVM-MD-01':'Study 1','LVM-MD-10':'Study 2',
                   'LVM-MD-03':'Study 3','LVM-MD-02':None}
