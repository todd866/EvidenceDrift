"""Claim-specific links. Reference numbers checked against Crossref and Europe PMC."""
from dose_margin import TRIALS

ORIGIN = '10.1097/YIC.0b013e32832a8eb2'
WANG = '10.1185/03007995.2015.1014028'
FIRST = '10.1017/S1092852921000936'
LATER = '10.1017/S1092852923002249'
EDGES = [
    ('PMC3056172', 44, ORIGIN, 'proposed half-placebo benchmark'),
    (FIRST, 21, ORIGIN, 'one-point benchmark'),
    (FIRST, 22, WANG, 'one-point benchmark'),
    (LATER, 26, FIRST, 'quotes week-eight 1.03'),
    (LATER, 33, ORIGIN, 'one-point benchmark'),
]
# Independent transcription of LATER Methods, page 2.
FOLLOWUP = {'NCT01140906','NCT01153009','NCT01163266',
            'NCT01422213','NCT01255787','NCT02389816'}


def overlap(a, b):
    a, b = set(a), set(b)
    return len(a & b), len(a | b), sorted(b-a)


if __name__ == '__main__':
    assert overlap(TRIALS, FOLLOWUP) == (6,6,[])
    assert overlap({'A','B'}, {'B','C'}) == (1,3,['C'])
    print('shared, unique, new trial IDs', overlap(TRIALS, FOLLOWUP))
    print('both doses in Table 2', sorted(k for k,v in TRIALS.items() if v[0]))
