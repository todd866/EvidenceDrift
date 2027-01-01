"""Off-island recruitment and sampling in a two-occupation transmission model."""
import sys
from pathlib import Path
from scipy.optimize import brentq
from islandwork import child, selected, common, read


def replace(g, donor, m):
    if not 0 <= m <= 1:
        raise ValueError("replacement outside available places")
    return tuple((1-m)*x+m*y for x, y in zip(g, donor))


def history(start, rates, s, access, f=.1, source=.07, inherit=1):
    """Replace adults before mating. Return newborn cohort frequencies."""
    d = o = men = child(start, start)
    donor = child(source, source)
    for m in rates:
        # access is the fraction of incoming women who enter diving,
        # expressed relative to the population participation rate f.
        d = replace(d, donor, m*access)
        o = replace(o, donor, m*(1-access*f)/(1-f))
        men = replace(men, donor, m)
        w, e = selected(d, s)
        a = f*w/(f*w+1-f)
        u = selected(o, 0)[1]
        sperm = selected(men, 0)[1]
        joint = (1-inherit)*a*f+inherit*min(f, a)
        men = child(a*e+(1-a)*u, sperm)
        d = child((joint*e+(f-joint)*u)/f, sperm)
        o = child(((a-joint)*e+(1-f-a+joint)*u)/(1-f), sperm)
    pop, dive, other = (selected(g, 0)[1] for g in (men, d, o))
    return pop, dive, other, (dive+other)/2


def schedules(m=.01, n=45):
    pulse = 1-(1-m)**n
    return {'none': [0]*n, 'early': [pulse]+[0]*(n-1),
            'steady': [m]*n, 'late': [0]*(n-1)+[pulse]}


def solve(start, rates, access, target, **kw):
    def run(s):
        return history(start, rates, s, access, **kw)
    s = brentq(lambda v: run(v)[target]-.33, 0, 5)
    return s, *run(s)


if __name__ == '__main__':
    read(Path(sys.argv[1]))
    start = brentq(lambda p: common(p)-.33, 0, 1)
    print(f'start {start:.7f}')
    print('target access schedule s population divers others balanced')
    for target in [0, 3]:
        for access in [1, 0]:
            for label, rates in schedules().items():
                result = solve(start, rates, access, target)
                print(target, access, label, *(f'{x:.6f}' for x in result))
    print('steady rate, access, s for balanced, population, divers, others, balanced')
    for m in [.0025, .005, .01, .02]:
        for access in (1, 0):
            print(m, access, *(f'{x:.6f}' for x in solve(start, [m]*45, access, 3)))
    print('random recruitment of daughters, balanced target, steady')
    for access in (1, 0):
        print(access, *(f'{x:.6f}' for x in solve(start, [.01]*45, access, 3, inherit=0)))
    print('pulse generations before final mating, access, endpoint at steady balanced solution')
    print('population, divers, others, balanced, diver sampling weight giving .33')
    for access in (1, 0):
        s = solve(start, [.01]*45, access, 3)[0]
        for lag in (0, 1, 2, 3, 5, 10, 20, 30, 44):
            rates = [.0]*45
            rates[44-lag] = schedules()['early'][0]
            pop, d, o, b = history(start, rates, s, access)
            print(lag, access, *(f'{x:.6f}' for x in (pop, d, o, b, (.33-o)/(d-o))))
    print('fixed s, no immediate entry: m source steady_pop late_pop steady_half late_half crossing')
    s = solve(start, [.01]*45, 0, 3)[0]
    for m in (.0025, .005, .01, .02):
        for source in (.04, .07, .10):
            rates = schedules(m)
            p, d, o, h = history(start, rates['steady'], s, 0, source=source)
            q, e, u, k = history(start, rates['late'], s, 0, source=source)
            print(m, source, *(f'{x:.6f}' for x in (p, q, h, k, (o-u)/((e-u)-(d-o)))))
    print('same s across access and timing: access, lag or steady, population, divers, others, balanced')
    for access in (0, .5, 1):
        for lag in (None, 0, 1, 2):
            rates = [.01]*45 if lag is None else [0]*45
            if lag is not None:
                rates[44-lag] = schedules()['early'][0]
            print(access, lag, *(f'{x:.6f}' for x in history(start, rates, s, access)))
    print('matched neutral retention: m access matched pulse, steady population and half, late population and half')
    for m in (.0025, .005, .01, .02):
        for access in (0, .5, 1):
            rates = [m]*45
            neutral = history(start, rates, 0, access)[0]
            pulse = (start-neutral)/(start-.07)
            late = [0]*44+[pulse]
            assert abs(history(start, late, 0, access)[0]-neutral) < 1e-12
            a = history(start, rates, s, access)
            b = history(start, late, s, access)
            print(m, access, *(f'{x:.6f}' for x in (pulse,a[0],a[3],b[0],b[3])))
