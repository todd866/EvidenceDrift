"""Published aggregate correlations and hypothetical histories. Python 3.11+."""
from fractions import Fraction as Q
from itertools import product

# von Rueden et al. 2011 table 1, partial r given log age, units .001
FI = 651
OUTCOMES = {"births": (328, 358), "surviving": (362, 424)}


def partition(f, i, r=FI):
    """Commonality analysis for two standardized residual predictors."""
    f, i, r = (Q(x, 1000) for x in (f, i, r))
    uf = (f - r*i)**2 / (1 - r*r)
    ui = (i - r*f)**2 / (1 - r*r)
    return uf, ui, f*f - uf, i*i + uf


def exposure(loads, risk):
    """Expected hits, expected distinct people hit, maximum individual risk."""
    probs = [1 - (1-risk)**n for n in loads]
    return risk*sum(loads), sum(probs), max(probs)


def histories():
    for name, loads in [('self', [1]*10), ('rotation', [1]*10),
                        ('delegation', [5, 5]+[0]*8)]:
        for risk, bouts in product([Q(1, 10), Q(1, 20)], [0, 1]):
            if name == 'self' and risk != Q(1, 10):
                continue
            # One optional bout exposure per person, same risk as a baseline call.
            hits, people, peak = exposure(loads, risk)
            if bouts:
                hits, people, peak = hits+1, 1+Q(9, 10)*people, Q(1, 10)+Q(9, 10)*peak
            yield name, risk, bouts, hits, people, peak


def show(values):
    return ' '.join(f'{float(x):.5f}' for x in values)


if __name__ == '__main__':
    print("outcome unique_fight unique_influence shared joint_R2")
    for outcome, pair in OUTCOMES.items():
        print(outcome, show(partition(*pair)))
    print("role risk bouts_per_person hits distinct_people maximum_personal_probability")
    for name, risk, bouts, *values in histories():
        print(name, float(risk), bouts, show(values))
