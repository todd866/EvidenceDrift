"""Invert rounded rates and both CI endpoints jointly at fixed event counts."""
import re
import sys
import xml.etree.ElementTree as ET

import numpy as np
from scipy.special import gammaincinv


def read(path):
    texts = [''.join(p.itertext()) for p in ET.parse(path).iter('p')]
    paragraph, = [s for s in texts if '483 new cases of diabetes' in s]
    triples = re.findall(r'(\d+\.\d) \(95% CI: (\d+\.\d) to (\d+\.\d)\)', paragraph)
    total, peak, adult = [tuple(map(float, t)) for t in triples]
    if '50–59' not in paragraph or peak != (16.4, 15.9, 16.9):
        raise ValueError('revisit age band')
    return {'all': total, 'adult': adult, '50-59': peak}


def factors(k):
    z = 1.96 / np.sqrt(k)
    return {'Wald': (1-z, 1+z), 'log': (np.exp(-z), np.exp(z)),
            'Garwood': (gammaincinv(k, .025)/k, gammaincinv(k+1, .975)/k)}


def compatible(triple, pair):
    r, l, u = triple
    a, b = pair
    # Positive observed lower bounds exclude nonpositive Wald multipliers.
    safe = np.where(a > 0, a, 1)
    lo = np.maximum(np.maximum(r-.05, (l-.05)/safe), (u-.05)/b)
    hi = np.minimum(np.minimum(r+.05, (l+.05)/safe), (u+.05)/b)
    return (a > 0) & (lo <= hi + 1e-12)


def report(path):
    rows = read(path)
    counts = np.arange(1, 6001)
    for name, pair in factors(counts).items():
        for label, triple in rows.items():
            hits = counts[compatible(triple, pair)]
            allowed = hits[hits == 483] if label == 'all' else hits[hits <= 483]
            print(name, label, triple, 'matches', len(allowed),
                  'in 1..6000:', (int(hits.min()), int(hits.max())) if hits.size else '-')
        print('minimum width 50-59 with <=483 cases: %.3f' %
              (16.35 * min((pair[1]-pair[0])[:483])))


if __name__ == '__main__':
    report(sys.argv[1])
