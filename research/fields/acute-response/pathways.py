"""Public metadata and protocol checks. Abstract CIs transcribed in CES-D points."""
import hashlib
import json
from statistics import NormalDist
from urllib.request import urlopen

import pymupdf

trial = 'NCT03025139'
with urlopen('https://clinicaltrials.gov/api/v2/studies/' + trial, timeout=40) as r:
    study = json.load(r)['protocolSection']
assert study['statusModule']['lastUpdatePostDateStruct']['date'] == '2022-07-21'
[outcome] = study['outcomesModule']['primaryOutcomes']
assert 'Hochberg' in outcome['description'] and 'two p-values for each intervention' in outcome['description']
print(outcome['timeFrame'])
with urlopen('https://cdn.clinicaltrials.gov/large-docs/39/' + trial + '/Prot_SAP_000.pdf', timeout=40) as r:
    pdf = r.read()
assert hashlib.sha256(pdf).hexdigest() == 'fd2124eba8e87ca429819faf65771fe25b0268e732a1ecde212f65b1e1e907a7'
with pymupdf.open(stream=pdf, filetype='pdf') as doc:
    pages = [' '.join(doc[i].get_text().split()) for i in (27, 28)]
assert 'May 6, 2019 changed this from co-primary to secondary' in pages[0]
assert all('Dunnett' in page for page in pages)
assert 'CES-D at T4' in pages[1]

# DOI 10.1200/JCO.21.00279, abstract Results. Times T2 then T4.
data = {'MAPs': [(-4.7, -7.5, -1.9), (-3.7, -6.6, -0.8)],
        'SE': [(-4.0, -6.9, -1.1), (-2.8, -5.9, 0.2)]}
normal = NormalDist()
for arm, rows in data.items():
    bounds = []
    for point, lo, hi in rows:
        # Outer envelope allowing independent rounding of each reported number.
        p = [2 * normal.cdf(-normal.inv_cdf(.975) * 2 * (abs(point) + sign * .05)
                            / (hi - lo - sign * .10)) for sign in (1, -1)]
        print(arm, point, [round(x, 6) for x in p])
        bounds.append(p)
    early, late = bounds
    assert early[1] < .025
    assert late[1] < .05 if arm == 'MAPs' else late[0] > .05
    print(arm, 'early at .027', early[1] < .027, 'both at .05', late[1] < .05)
