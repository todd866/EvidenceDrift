"""PHQ-9 arithmetic using aggregate Mayuge results, Tables 3, 4 and 6."""
from fractions import Fraction as F


def totals(n, mean100):
    return [s for s in range(27*n+1) if abs(200*s - 2*n*mean100) < n]


def bounds(N, n, m, early, late):
    # Change = late minus early for those measured twice.
    changes = []
    for k in range(n+m-N, min(n, m)+1):
        for a in totals(n, early):
            for b in totals(m, late):
                lower = max(0, b-27*(m-k)) - min(a, 27*k)
                upper = min(b, 27*k) - max(0, a-27*(n-k))
                changes.extend([lower, upper])
    return min(changes), max(changes)


print('control share of raw narrowing', float(F(1505-1097, 1505-1097+319-178)))
print('control paired total change', bounds(144, 129, 132, 1505, 1097))
print('treatment paired total change', bounds(148, 129, 131, 178, 319))
assert bounds(144, 129, 132, 1505, 1097)[1] == -169
# Synthetic feasibility example using only sample sizes and raw means.
paired = [2]*115 + [0]*9
for scores, n, y in [(paired+[0]*5, 129, 178), (paired+[27]*6+[26], 131, 319)]:
    assert len(scores) == n and sum(scores) in totals(n, y)
    assert all(0 <= x <= 27 for x in scores)
assert 201 - 24 == 177
print('prompt attenuation using reported coefficients', 177/(709+177))
print('nonrandom interaction', (1643-659)/100)
