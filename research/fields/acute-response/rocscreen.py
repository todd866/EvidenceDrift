import json, subprocess, urllib.parse, time
QUERY = ('SRC:MED AND FIRST_PDATE:[2026-01-01 TO 2026-12-31] AND '
         'TITLE_ABS:(cancer OR carcinoma OR tumor OR malignancy OR lymphoma OR myeloma OR leukemia) '
         'AND ABSTRACT:sensitivity AND ABSTRACT:specificity AND ABSTRACT:AUC')


def collect():
    cursor = '*'
    records = {}
    while True:
        params = dict(query=QUERY, format='json', pageSize=200, resultType='core', cursorMark=cursor)
        url = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?' + urllib.parse.urlencode(params)
        result = json.loads(subprocess.check_output(['curl', '-fsSL', '--retry', '3', '--max-time', '70', url]))
        rows = result['resultList']['result']
        assert rows
        for r in rows:
            assert r['id'] not in records
            records[r['id']] = [r.get(k, '') for k in ('doi', 'title', 'abstractText', 'pmcid')]
        if len(records) == result['hitCount']:
            return records
        cursor = result['nextCursorMark']
        time.sleep(0.4)

import re
import html
from decimal import Decimal as D


def limits(number, percent):
    unit = D('0.01') if percent else D(1)
    x = D(number) * unit
    radius = unit * D(10) ** D(number).as_tuple().exponent / 2
    return max(D(0), x - radius), min(D(1), x + radius)



NUM = r'(?:0\.\d+|1\.0+|(?:100|\d{1,2})(?:\.\d+)?\s*%)'
LABEL = r'(?:\b(?:roc[- ]?)?auc\b|\bsensitivity\b|\bspecificity\b)'
SEP = r'[\s,:=()\-]*(?:(?:of|was|is|at|were|value of)\s+)?[\s:=()]*'


def triples(abstract):
    s = ' '.join(html.unescape(re.sub('<[^>]*>', ' ', abstract)).split()).lower()
    groups = [[], [], []]
    for fmt in [f'(?P<label>{LABEL}){SEP}(?P<num>{NUM})(?![0-9])',
                rf'(?<![\d.])(?P<num>{NUM})\s*(?P<label>{LABEL})']:
        for m in re.finditer(fmt, s):
            label, raw = m['label'], m['num']
            key = 0 if label.endswith('auc') else 1 if label == 'sensitivity' else 2
            groups[key].append((m.start(), m.end(), limits(raw.rstrip('% '), '%' in raw)))
    for a in groups[0]:
        for b in groups[1]:
            for c in groups[2]:
                ordered = sorted([a,b,c])
                left, right = ordered[0][0], ordered[2][1]
                if right-left > 210 or any(x[1]>y[0] for x,y in zip(ordered, ordered[1:])):
                    continue
                if len(re.findall(LABEL,s[left:right])) != 3:
                    continue
                low, high = a[2]
                p, q = b[2], c[2]
                yield p[0]*q[0] > high or 1-(1-p[1])*(1-q[1]) < low, s[left:right]

def report(records):
    from hashlib import sha256
    parsed = {k: list(triples(v[2])) for k, v in records.items()}
    leads = {k for k, ts in parsed.items() if any(bad for bad, _ in ts)}
    for label, ids in [('records', records), ('parsed', [k for k in parsed if parsed[k]]),
                       ('leads', leads)]:
        print(label, len(ids), sha256('\n'.join(sorted(ids)).encode()).hexdigest())
    print('windows', sum(map(len, parsed.values())),
          'flagged', sum(bad for ts in parsed.values() for bad, _ in ts))
    return leads


if __name__ == '__main__':
    print('Candidate PMIDs for manual review only', sorted(report(collect())))
