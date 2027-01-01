"""FLIRT. Public metadata and synthetic examples only."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from statistics import mean, median
from urllib.request import urlopen
import json
import re


def get(url):
    with urlopen(url, timeout=40) as r:
        return json.load(r)


def audit():
    trial = get('https://clinicaltrials.gov/api/v2/studies/NCT05634707')
    p = trial['protocolSection']
    assert p['statusModule']['lastUpdatePostDateStruct']['date'] == '2026-11-23'
    assert p['statusModule']['whyStopped'] == 'Low accrual'
    assert p['statusModule']['overallStatus'] == 'TERMINATED'
    assert p['designModule']['enrollmentInfo'] == {'count':10,'type':'ACTUAL'}
    assert not trial['hasResults']
    outcomes = p['outcomesModule']
    assert 'LAMP1' in outcomes['primaryOutcomes'][0]['measure']
    assert len(outcomes['secondaryOutcomes']) == 5
    assert 'survival' not in json.dumps(outcomes).lower()
    for doi, digest in [
        ('noad179.0998','a0bf78caa58f58a05007fba57802517fcbfc27e31853d21b7f49e5bd7e7407c8'),
        ('noag189.373','5f4d6f169b9b674427788a794d0a584fcbdb16622ac4a257ccf50f44c6e90cf5'),
        ('noag245.040','54506e5c0205397f298cd99e0861b6a5c60c07065fe837190586de1ba4371eb7')]:
        raw = get('https://api.crossref.org/works/10.1093/neuonc/'+doi)['message']['abstract']
        assert sha256(raw.encode()).hexdigest() == digest
        text = ' '.join(re.sub('<[^>]*>', '', raw).split())
        assert 'NCT05634707' in text and 'LAMP1' in text
        if doi.startswith('noad'):
            assert 'randomize 30 patients' in text
            continue
        for term in ['10 patients enrolled','3 randomized to TMZ only and 4 to TMZ+FLX',
                     'All control participants crossed over','indeterminate trends',
                     '14 months','12 months']:
            assert term in text, term
        if doi == 'noag245.040':
            assert '84% of myeloid' in text and '25% in combination group, p = 0.031' in text
    print('Registry and three abstracts checked')


def examples():
    labels = list(combinations(range(7),3))
    assert len(labels) == 35
    print('possible k,n through 35',[(k,n) for n in range(1,36) for k in range(1,n+1)
                                      if 61*n <= 2000*k <= 63*n])
    times = [5,8,11,14,17,20,23]
    assert median(times) == 14
    gaps = [median([t for i,t in enumerate(times) if i not in c]) -
            median([times[i] for i in c]) for c in labels]
    print('synthetic median differences',min(gaps),max(gaps))
    # Equal total cell counts per arm. Hold each patient's denominator fixed.
    for a,b in [([7560,420,420],[2125,125,125,125]),([8400,0,0],[1000,500,500,500])]:
        assert sum(a)==8400 and sum(b)==2500
        def avg(nums,ds):
            assert len(nums)==len(ds) and all(0<=x<=d for x,d in zip(nums,ds))
            return mean(Q(x,d) for x,d in zip(nums,ds))
        print('synthetic patient means',float(avg(a,[9000,500,500])),
              float(avg(b,[8500,500,500,500])))


if __name__ == '__main__':
    examples()
    audit()
