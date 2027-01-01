"""Figure 4 time-unit diagnostic. Standard library only."""
from hashlib import sha256
import json
from math import erfc, exp, sqrt, isclose
from sys import argv
from urllib.request import urlopen


def sources():
    url = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC13603272.1/behavsci-16-01498-g004.webp'
    assert sha256(urlopen(url, timeout=45).read()).hexdigest() == (
        '8cc7434419547f0afe7fd1757ce8ce2b3e1dfa9c8ccf1319836f3ba1a8be6453')
    for pmid, terms in [
        (34823025, ['ACTRN12612000026820', 'Climate group', '0.12', 'mean baseline levels']),
        (38670742, ['ACTRN12613000723785', 'year-by-year', '0.69',
                    'no difference in the predicted probability', '72 months'])]:
        url = ('https://www.ebi.ac.uk/europepmc/webservices/rest/search?'
               f'query=EXT_ID:{pmid}%20AND%20SRC:MED&format=json&resultType=core')
        record, = json.load(urlopen(url, timeout=45))['resultList']['result']
        abstract = record['abstractText'].replace('·', '.')
        for phrase in terms:
            assert phrase in abstract, phrase


def diagnostic(years_per_unit):
    # Newton held fixed. Change the coordinate for the Teesson slope and its SE.
    a, s = -2.12, .988
    b, t = -.371 * years_per_unit, .085 * years_per_unit
    assert isclose(b * (6 / years_per_unit), -.371 * 6)
    assert isclose(b / t, -.371 / .085)
    # Two-row DerSimonian-Laird random effects with a normal interval.
    tau2 = max(0., ((a-b)**2 - s*s - t*t)/2)
    w = (t*t+tau2)/(s*s+t*t+2*tau2)
    m = w*a + (1-w)*b
    se = sqrt(w*(s*s+tau2))
    return [exp(m+k*se) for k in (0,-1.96,1.96)] + [erfc(abs(m/se)/sqrt(2)), w]


if __name__ == '__main__':
    if '--source' in argv:
        sources()
    assert [round(x, 2) for x in diagnostic(1)[:3]] == [.38, .07, 1.93]
    assert diagnostic(1)[2] > 1 and diagnostic(3)[2] < 1
    print('years per slope unit, OR, lo, hi, p, Newton weight')
    for f in (1/12, 1, 2, 3, 6):
        print(f, *(f'{x:.6g}' for x in diagnostic(f)))
