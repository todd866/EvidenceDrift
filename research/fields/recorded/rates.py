"""MNCM 2023 Summary Report, Rates Over Time, tenths of a percentage point."""
from fractions import Fraction as F
from itertools import pairwise

series = {
    'adult6': ([485,479,453,473,511],[113,110,103,101,103]),
    'adult12': ([418,396,439,444,497],[101,99,106,101,110]),
    'youth6': ([434,455,427,454,457],[80,85,74,70,75]),
    'youth12': ([389,356,401,389,419],[78,70,70,69,73]),
}

def sign(lo,hi):
    return '+' if lo>0 else '-' if hi<0 else '?'

for name,(follow,remit) in series.items():
    assert len(follow)==len(remit)==5
    print(name,'year, documented change pp, ratio change pp, rounding interval pp, signs')
    for year,((f,r),(g,s)) in enumerate(pairwise(zip(follow,remit)),2020):
        assert 0<r<=f<=1000 and 0<s<=g<=1000
        lo=100*(F(2*s-1,2*g+1)-F(2*r+1,2*f-1))
        hi=100*(F(2*s+1,2*g-1)-F(2*r-1,2*f+1))
        diff=100*(F(s,g)-F(r,f))
        assert lo<=diff<=hi
        signs=sign(s-r-1,s-r+1)+sign(lo,hi)
        print(year,*(f'{float(z):+.3f}' for z in (F(s-r,10),diff,lo,hi)),signs)
        if year==2023:
            print('ratio %',round(100*r/f,3),round(100*s/g,3))
            if name.endswith('12'):
                assert signs=='+-'
