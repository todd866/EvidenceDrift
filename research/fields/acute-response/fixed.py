"""Sheehan et al., 2011, pp. 77–78. Published percentages, not patient records."""
from itertools import product

# n, symptom, function, joint. MADRS subset overlaps HAM-D. Visits overlap.
cohorts = {
    'MDD HAM-D acute': (1419,38,32,23),
    'MDD HAM-D extension': (1419,48,40,34),
    'MDD MADRS acute': (755,57,37,31),
    'MDD MADRS extension': (755,68,52,48),
    'GAD HAM-A acute': (1847,30,45,25),
}

def possible(n, pct):
    return [i for i in range(n+1) if abs(100*i - pct*n)*2 <= n]

def audit(n, s, f, j):
    rows = []
    for a,b,c in product(*(possible(n,p) for p in (s,f,j))):
        both, symptom_only, function_only, neither = c, a-c, b-c, n-a-b+c
        if min(both, symptom_only, function_only, neither) < 0:
            continue
        wrong = symptom_only + function_only
        # Best of all four deterministic mappings from one symptom bit.
        assert wrong == min(wrong,n-wrong,b,n-b)
        rows.append((100*(a-b)/n,100*wrong/n,100*symptom_only/a,100*function_only/b))
    assert rows
    return [(min(col),max(col)) for col in zip(*rows)]

results = {name:audit(*x) for name,x in cohorts.items()}
for name, bounds in results.items():
    print(name, *(f'{lo:.2f}..{hi:.2f}' for lo,hi in bounds))
m,g = results['MDD HAM-D acute'], results['GAD HAM-A acute']
assert m[0][0] > 0 > g[0][1]
assert m[1][0] > 22 and g[1][0] > 23
assert m[2][0] > 37 and g[3][0] > 42
assert results['MDD HAM-D extension'][1][1] < m[1][0]
