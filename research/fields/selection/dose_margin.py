"""PMID 34657638 Table 2. Week 8 placebo contrasts and SEs by NCT."""
from math import sqrt

# 10 mg, 20 mg. None means no such arm.
TRIALS = {
    'NCT01140906': (None, (-7.09,1.08)),
    'NCT01153009': (None, (-2.75,1.21)),
    'NCT01163266': ((-2.19,1.15),(-3.64,1.16)),
    'NCT01422213': ((-4.70,.89),(-6.70,.88)),
    'NCT01255787': ((-2.42,1.05),(-2.40,1.04)),
    'NCT02389816': ((-2.66,1.00),(-3.07,1.00)),
}


def compare(rho, omit=None):
    from order import dl
    contrasts = []
    for key, (low, high) in TRIALS.items():
        if low is None or key == omit:
            continue
        x,a = low
        y,b = high
        contrasts.append((x-y, sqrt(a*a+b*b-2*rho*a*b)))
    return dl(contrasts)[:3]


if __name__ == '__main__':
    from order import dl
    for i in (0,1):
        print('placebo', i, dl([v[i] for v in TRIALS.values() if v[i]])[:3])
    for rho in (.4,.5,.6):
        print(rho, compare(rho))
    for key, (low, high) in TRIALS.items():
        if low:
            print('omit',key,compare(.5,key))
