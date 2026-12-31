"""Sensitivity to unobserved binary outcomes. Positive favours DNG."""
from fractions import Fraction as F
from hta import possible


def limits(d,r):
    def span(arm):
        events,seen,total=arm
        if not 0<=events<=seen<=total or total==0:
            raise ValueError('invalid arm')
        return F(events,total),F(events+total-seen,total)
    dl,dh=span(d)
    rl,rh=span(r)
    return rl-dh,rh-dl


def check(text):
    for phrase in ('Seven-hundred six and 288','50.5% [280/574]', '72.8% [171/235]', '22.3%'):
        if phrase not in text:
            raise ValueError('recheck abstract')
    print('compatible counts',possible(574,505),possible(235,728))
    for x in (280,290):
        for n,m in [(574,235),(716,288),(734,294)]:
            a,b=limits((x,574,n),(171,235,m))
            print(x,n,m,round(float(100*a),4),round(float(100*b),4))
