"""HAMLETT cost utility Table 3. DR/D minus maintenance, EUR and QALYs."""
from fractions import Fraction as F

# Preserve displayed precision for rounding checks.
ROWS = {
    'societal': (23563,'-0.077',-27430),
    'healthcare': (20642,'-0.077',-24509),
    'winsorized': (5499,'-0.077',-9366),
    'group_mean': (23708,'-0.095',-28466),
    'sample_mean': (23380,'-0.069',-26823),
    'knn': (23954,'-0.1',-28977),
    'male': (38795,'-0.102',-43915),
    'female': (-1850,'-0.024',669),
}
PRICE = 50000


def audit():
    for name,(cost,q,benefit) in ROWS.items():
        residual = F(q)*PRICE - cost - benefit
        # Both cost and net benefit round to euros, effect to shown digits.
        assert abs(residual) <= 1 + F(PRICE, 2*10**len(q.split('.')[1]))
        assert (benefit>0) == (name=='female')
        print(name, 'rounding residual EUR', residual, 'later QALYs to tie at zero later cost',
              float(F(-benefit,PRICE)))
    # Equal-weight illustration only, holding utilities and all other costs fixed.
    # This is NOT the regression-adjusted influence of the four participants.
    for key in ('societal','healthcare','winsorized'):
        loss = -ROWS[key][2]
        print(key, 'hypothetical EUR per affected participant for tie', F(loss*168,4))


if __name__ == '__main__':
    audit()
