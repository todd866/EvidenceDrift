"""Aggregate counts only. Reference numbers follow eFigure 3a, Levis et al. BMJ m4022.
Supplement levb060499.ww.pdf SHA256 dddce48fc030187497d3fecfaac6a17a4fd49dd46c6dfb8d120f8d3be7965eb6.
"""
from fractions import Fraction as F
from itertools import product

# Sensitivity, specificity and upper 95% limit of specificity, in percent.
rows = [
 (100,95,100),(80,76,81),(67,91,94),(83,86,91),(92,87,91),(73,84,90),
 (81,85,90),(100,87,90),(89,81,85),(86,32,41),(92,76,82),(65,95,99),
 (76,85,89),(100,97,98),(97,91,96),(100,81,88),(100,51,60),(60,82,86),
 (77,89,92),(65,85,90),(88,66,74),(96,86,90),(93,69,74),(94,50,63),
 (96,94,96),(81,92,95),(51,92,96),(92,81,90),(69,84,90),(50,75,85),
 (43,93,96),(100,91,94),(33,95,97),(57,88,94),(100,73,85),(89,45,51)]
assert len(rows)==36
q, r = F(30,215), F(51,215)
def fit(se,sp):
    assert se > 100-sp
    return 100-sp <= 100*q and 100*r <= se

assert not fit(85,84)
for shift in (F(0), F(1,2)):
    compatible = [k for k,(s,p,u) in enumerate(rows,1) if fit(min(100,s+shift),min(100,p+shift))]
    assert len(compatible) == (15 if not shift else 17)
    print('fit, rounding allowance',shift,len(compatible),compatible)
outside = [k for k,(s,p,u) in enumerate(rows,1) if 100-u-F(1,2)>100*q]
assert len(outside) == 11
print('even upper specificity endpoint plus rounding below requirement',len(outside),outside)
# No inference about population differences from these descriptive checks.
def pos_among_neg(n,screen,interview):
    return [F(screen-overlap,n-interview)
            for overlap in range(max(0,screen+interview-n),min(screen,interview)+1)]
peer = pos_among_neg(297,40,14)
control = pos_among_neg(315,78,23)
diffs = [c-p for c,p in product(control,peer)]
assert len(diffs)==360
assert min(diffs)==F(3885,283*292) and max(diffs)==F(14482,283*292)
for label,v in [('peer',peer),('control',control),('gap',diffs)]:
    print(label,float(100*min(v)),float(100*max(v)))
