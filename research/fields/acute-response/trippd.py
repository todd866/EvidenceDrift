"""TRIPPD Tables 3 and 4, USPSTF evidence tables. Manual aggregate transcription."""
from math import exp, log, sqrt
from itertools import product

def compatible(k, pct):
    return [n for n in range(k, 200*k//(2*pct-1)+1)
            if (2*pct-1)*n <= 200*k <= (2*pct+1)*n]

def crude(i, c):
    rr = (98/i)/(60/c)
    se = sqrt(1/98-1/i+1/60-1/c)
    return rr, exp(log(rr)-1.96*se), exp(log(rr)+1.96*se)

for medication, counseling, plus, diagnosed in [(67,20,70,78),(169,54,176,194)]:
    assert plus > min(medication, counseling)
    both = medication + counseling - plus
    assert max(medication, counseling) <= plus <= min(diagnosed, medication+counseling)
    print('if plus denotes union, both:', both)

i, c = compatible(98,45), compatible(60,35)
assert i == [216,217,218,219,220] and c == [170,171,172,173]
m, u = compatible(44,50), compatible(54,29)
assert min(m) + min(u) - max(i) == 52
print('intervention, usual, married, unmarried', i, c, m, u)
print('review percentages', 9800/219, 6000/178, 'RR and crude CI', crude(219,178))
values = [crude(a,b) for a,b in product(i,c)]
print('ranges RR, lower, upper', [(min(x),max(x)) for x in zip(*values)])
assert all(r > 1 for r,_,_ in values)
print('lower endpoint above one', sum(low>1 for _,low,_ in values), 'of', len(values))
