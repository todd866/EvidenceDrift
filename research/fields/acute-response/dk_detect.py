"""Conservative bounds on MDI score bands vs interview strata, PMC8105936 Table 3."""
from functools import cache
from itertools import combinations_with_replacement
import sys
import xml.etree.ElementTree as ET

# n, mean times ten, SD times ten
groups = ((46, 302, 79), (58, 264, 73), (164, 315, 69), (159, 360, 57))
if len(sys.argv) == 2:
    tables = ET.parse(sys.argv[1]).findall('.//table-wrap')
    rows = [[(''.join(c.itertext())).strip() for c in tr] for tr in tables[2].findall('.//tr')]
    assert tuple((int(r[1]), int(r[2].replace('.', '')), int(r[3].replace('.', '')))
                 for r in rows[1:5]) == groups
    assert [[int(c.text) for c in list(tr)[1:4]] for tr in tables[1].findall('.//tr')[1:3]] == [
        [237, 19, 256], [203, 41, 244]]

def ceil(a, b):
    return -(-a // b)

@cache
def errors(i, lo, hi, moments=True):
    n, m, s = groups[i]
    if lo > hi:
        return n
    # Units of 1/20, inclusive rounding envelope.
    left, right = 2*m-1, 2*m+1
    lower = 0
    for gap, span in [(left-20*hi, 50-hi), (20*lo-right, lo)]:
        if gap > 0:
            lower = max(lower, ceil(n*gap, 20*span))
            if moments:
                # One-sided Chebyshev for the empirical distribution.
                lower = max(lower, ceil(n*gap**2, gap**2 + (2*s+1)**2))
    cap = max(lo*hi, (50-lo)*(50-hi))
    if cap and moments:
        # Minimise the convex quadratic over all means in the envelope.
        x = min(right, max(left, 10*(lo+hi)))
        value = (n-1)*(2*s-1)**2 + n*(x-20*lo)*(x-20*hi)
        lower = max(lower, ceil(value, 400*cap))
    assert 0 <= lower <= n
    return lower

def audit(cuts, moments):
    bands = zip((0,)+cuts, cuts+(51,))
    return tuple(errors(i, a, b-1, moments) for i, (a, b) in enumerate(bands))

for moments in (False, True):
    fixed = audit((21, 26, 31), moments)
    results = [(sum(audit(c, moments)), c) for c in combinations_with_replacement(range(52), 3)]
    assert len(results) == 24804
    print('SD used', moments, 'published', fixed, sum(fixed), 'minimum lower bound', min(results))
assert audit((21, 26, 31), True) == (29, 5, 12, 0)
assert min(results)[0] == 19
assert 46 * (159**2 + 117**2) < 400 * 18 * 256
