"""Two exact covariance completions for the Table 5 MADRS summaries."""
from fractions import Fraction as F
from math import sqrt
from label_only import ARM_SE, ROWS

# DailyMed Table 5 adjusted changes, lower, higher, placebo, in hundredths.
MEANS = {1: (-2040,-2020,-1450), 3: (-1720,-1880,-1170),
         4: (-1430,-1560,-1280), 5: (-1300,-1440,-1080)}
Z = F(196,100)


def witness(r):
    total = variance = 0
    assert MEANS.keys() == ROWS.keys() == ARM_SE.keys()
    for study, arms in ROWS.items():
        a,b,p = ARM_SE[study]
        changes = MEANS[study]
        cov, effects = [], []
        for i, (_,d,l,u) in enumerate(arms):
            d,l,u = (F(str(v))*100 for v in (d,l,u))
            # Interior point of the one-decimal rounding bins.
            m = (l+u)/2
            effect = (d+m)/2
            half = (u-l)/2
            assert abs(effect-d) < 5 and abs(effect+changes[2]-changes[i]) < 5
            se = half/Z
            c = (ARM_SE[study][i]**2 + p*p - se**2)/2
            assert ARM_SE[study][i]**2 + p*p - 2*c == se**2
            assert abs(effect-Z*se-l) < 5 and abs(effect+Z*se-u) < 5
            cov.append(c)
            effects.append(effect)
        # Sylvester criterion for the covariance of (lower, higher, placebo).
        x,y = cov
        t = r*a*b
        assert a*a > 0 and a*a*b*b > t*t
        det = a*a*b*b*p*p + 2*t*x*y - a*a*y*y - b*b*x*x - p*p*t*t
        assert det > 0
        total += effects[1]-effects[0]
        variance += a*a+b*b-2*t
    scale = 100*len(ROWS)
    return total/scale, variance/scale**2


if __name__ == '__main__':
    first, second = witness(F(0)), witness(F(2,5))
    # Exact bridge to ArmContrast.ambiguous, in 1/800 MADRS units.
    assert first[0]*800 == second[0]*800 == -815
    assert first[1]*800**2 == 254000
    assert (first[1]-second[1])*800**2 == 101440
    assert Z**2*second[1] < first[0]**2 < Z**2*first[1]
    for d,v in (first, second):
        h = float(Z)*sqrt(v)
        print('difference, SE, nominal interval',float(d),sqrt(v),float(d)-h,float(d)+h)
