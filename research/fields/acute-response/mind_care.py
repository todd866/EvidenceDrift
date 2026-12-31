"""Zuidersma et al. Fig 1 and p. 27. Counts only, no estimated event times."""
from itertools import product

# Within each arm cells are drug, nonpharmacological, none and unknown.
# Nested drug (70) and placebo-only (21) are handled separately.
assert 70 + 21 + 17 + 40 + 45 + 15 == 208
assert 8 + 12 + 98 + 4 == 122
assert 70 + 17 + 8 == 95 and 40 + 12 + 21 + 45 + 98 == 216
counts = dict.fromkeys(range(8,15),0)
for a,b,x,y in product(range(7),repeat=4):
    if a+b+x+y != 14-(3+5):
        continue
    for m in range(5):
        n = 26-8-2-a-b-m
        usual = 20-x-y-(4-m)
        if 0 <= n <= 45 and 0 <= usual <= 98 and n+usual == 26:
            counts[8+a+x] += 1
assert all(counts.values())
for d,ways in counts.items():
    print(d, 42-d, round(100*(d/95-(42-d)/216),3), ways)
print('integer completions',sum(counts.values()))
for a,n,b,m in [(26,208,20,122),(16,168,26,143),(14,147,28,164)]:
    print(a,n,b,m,'crude difference pp',round(100*(a/n-b/m),3))
