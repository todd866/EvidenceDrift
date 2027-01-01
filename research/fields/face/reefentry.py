"""Separate occupational entry from departure in the Jeju-scale example."""
from scipy.optimize import brentq
from diverflow import schedules, solve
from islandwork import child, selected, common


def turnover(d, o, donor, m, access, vacancy, f=.1):
    """Return conditional genotype distributions of divers and other women."""
    if not (0 <= vacancy <= 1 and 0 <= access <= 1 and 0 <= m <= 1-f):
        raise ValueError('outside supported parameter range')
    arrival = m*access
    local = m*(1-access)*vacancy
    outside = m*(1-f*access)/(1-f)
    # A local recruit takes a slot from an outgoing diver. An incoming
    # non-diver then replaces her in the other occupation.
    return (tuple((1-arrival-local)*x+local*y+arrival*z for x,y,z in zip(d,o,donor)),
            tuple((1-outside)*y+outside*z for y,z in zip(o,donor)))


def run(start, rates, s, access, vacancy, source=.07, f=.1):
    d = o = child(start,start)
    donor = child(source,source)
    p = start
    for m in rates:
        sperm = (1-m)*p+m*source
        d,o = turnover(d,o,donor,m,access,vacancy,f)
        weight,egg = selected(d,s)
        a = f*weight/(f*weight+1-f)
        other = selected(o,0)[1]
        # With s >= 0 there are enough divers' daughters for all places.
        d = child(egg,sperm)
        o = child(((a-f)*egg+(1-a)*other)/(1-f),sperm)
        p = (a*egg+(1-a)*other+sperm)/2
    x,y = selected(d,0)[1],selected(o,0)[1]
    return p,x,y,(x+y)/2


def contrast(start, s, access, vacancy, m=.01):
    rates = schedules(m)
    a,b = (run(start,rates[k],s,access,vacancy) for k in ('steady','late'))
    return tuple(y-x for x,y in zip(a,b))


def threshold(start,s,vacancy,m=.01):
    def gap(access):
        return contrast(start,s,access,vacancy,m)[3]
    if gap(0) <= 0 or gap(1) >= 0:
        return None
    return brentq(gap,0,1)


if __name__ == '__main__':
    start = brentq(lambda p: common(p)-.33,0,1)
    s = solve(start,schedules()['steady'],0,3)[0]
    print('Seogwipo graduates among new members, earlier and 2024',69/88,25/27)
    print('separate report of members among graduates',47/156)
    print('fixed start and advantage',start,s)
    print('access vacancy steady and late: population, diver, other, balanced')
    for access in (0,.05,.1,.25,.5,1):
        for vacancy in (0,.5,1):
            values = [run(start,schedules()[k],s,access,vacancy) for k in ('steady','late')]
            print(access,vacancy,*('%.6f'%x for row in values for x in row))
    print('steady m, vacancy, access at equal survey, wait months in a 324-month uniform window')
    for m in (.0025,.005,.01,.02):
        for v in (0,.25,.5,.75,1):
            root = threshold(start,s,v,m)
            print(m,v,'none' if root is None else '%.6f %.2f'%(root,324*(1-root)))
    print('window, wait months, access, vacancy, late minus steady, population and balanced')
    for window in (24,36,324):
        for wait in (14,27):
            for v in (0,1):
                access = max(0,1-wait/window)
                diff = contrast(start,s,access,v)
                print(window,wait,'%.6f'%access,v,'%.6f %.6f'%(diff[0],diff[3]))
