"""Replay Table 1, then ask which observations separate the Lean paths."""
import hashlib
import subprocess
import sys
from pathlib import Path
from bowtie import solve

SHA = '889c8cd93450235fddc6f5b4af28861a1bc314da595bae2fb85bf52823e5211f'
ANCHORS = ('Totalno.ofrounds52720.14', 'Totalno.220231560.97',
           'No.ofroundswith≥1error1155<0.001', 'Errors/round(median)0.32.00.018',
           'Errors/round(range)0–20–9', 'ofrounds(median)1.18.60.012',
           'rounds(range)0–20–47', 'Timeforoneindividualerror(median)3.84.3')
KEYS = ('defect intercept detected benign rescued administered susceptible '
        'caught residual signal flag recovery exposure injury').split()
FIELDS = ('caught', 'residual', 'signal', 'recovery', 'administered')


def verify(pdf):
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != SHA:
        raise ValueError('unexpected PDF')
    raw = subprocess.check_output(['pdftotext', '-raw', str(pdf), '-'], text=True)
    for anchor in ANCHORS:
        if anchor not in ''.join(raw.split()):
            raise ValueError(anchor)


def bounds(positive, maximum):
    if not (positive >= 1 and maximum >= 1):
        raise ValueError('expected a positive observed maximum')
    return positive - 1 + maximum, positive * maximum


def first(y):
    return next((x for x in range(42) if (11+x)*72 > (55+y)*52), None)


def load(path):
    header, *lines = path.read_text().splitlines()
    if header.split() != KEYS or len(lines) != 128:
        raise ValueError('incomplete trace')
    rows = []
    for i, line in enumerate(lines):
        d, c, t, b, r, a, s = inputs = [(i >> j) & 1 for j in range(7)]
        left = d*(1-c)
        hit = left*t
        exposed = left*(1-hit*r)*a
        expected = inputs + [d*c, left, hit, max(hit,b), hit*r, exposed, exposed*s]
        if list(map(int, line.split())) != expected:
            raise ValueError(f'path {i}')
        rows.append(dict(zip(KEYS, expected, strict=True)))
    return rows


def stages(rows):
    fixed = dict(intercept=0, detected=1, benign=0, rescued=1)
    for name, release in [('perfect', ()), ('early', ('intercept',)),
                          ('misses', ('detected',)), ('queries', ('benign',)),
                          ('failed recovery', ('rescued',))]:
        for k in release:
            del fixed[k]
        yield name, [p for p in rows if all(p[k] == v for k,v in fixed.items())]


if __name__ == '__main__':
    base = Path(sys.argv[1])
    verify(base/'rounds.pdf')
    print('flag difference pp', 100*(11/52-55/72), 'event bounds',
          bounds(11,2), bounds(55,9), 'first reversal by y', [first(y) for y in range(18)])
    for name, rows in stages(load(base/'readback.rows')):
        for target in ('defect','residual','exposure','injury'):
            choices, pair = solve(rows,target,FIELDS,chart=('flag',))
            print(name,target,choices or ('collision',pair))


def certificate(read_hits, read_clean, comparison_hits, comparison_clean):
    """Each count is a distinct independently adjudicated unflagged round."""
    counts = read_hits, read_clean, comparison_hits, comparison_clean
    if (any(type(v) is not int or v < 0 for v in counts)
            or read_hits + read_clean > 41 or comparison_hits + comparison_clean > 17):
        raise ValueError('infeasible review counts')
    low = 18*read_hits - 517 - 13*(17-comparison_clean)
    high = 18*(41-read_clean) - 517 - 13*comparison_hits
    return low, high, ('reversed' if low > 0 else 'excluded' if high <= 0 else 'open')
