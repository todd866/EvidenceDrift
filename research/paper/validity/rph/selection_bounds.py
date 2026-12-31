"""Sensitivity to differential attendance in a binary class model."""
from fractions import Fraction as F
import csv
import sys


def bounds(cases,total,factor):
    if not (0<cases<total and factor>=1):
        raise ValueError('invalid count or attendance factor')
    other=total-cases
    return F(cases,cases+factor*other),F(factor*cases,factor*cases+other)


def compatible(n,tenths):
    # Nearest tenth of one percent, ties upward.
    return [x for x in range(n+1) if (2*tenths-1)*n <= 2000*x < (2*tenths+1)*n]


if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['max_attendance_ratio','lower_pct','upper_pct'])
    for k in (1,2,5,10):
        out.writerow([k,*(round(float(100*x),3) for x in bounds(267,4810,k))])
