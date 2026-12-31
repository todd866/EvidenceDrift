"""DailyMed Table 5, adult MADRS studies only. No workbook inputs."""
from math import sqrt, isclose
from statistics import mean

# Study: (mg, drug minus placebo, unadjusted lower, upper) in MADRS points.
# https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=cb1e9df4-dd74-4073-9d78-bb55593dd000
ROWS = {
    1: ((5,-5.9,-8.6,-3.2), (10,-5.7,-8.5,-2.9)),
    3: ((15,-5.5,-7.7,-3.4), (20,-7.1,-9.2,-5.0)),
    4: ((15,-1.5,-3.9,0.9), (20,-2.8,-5.1,-0.4)),
    5: ((10,-2.2,-4.5,0.1), (20,-3.6,-5.9,-1.4)),
}


def summary(rho):
    """Equal study weights. Independent studies, common within-study correlation."""
    if not -1 <= rho <= 1:
        raise ValueError('Invalid correlation')
    n = len(ROWS)
    total = cross = 0
    for low, high in ROWS.values():
        assert low[0] < high[0]
        for _, d, l, u in (low, high):
            assert abs(d - (l+u)/2) <= .051
        x, y = [(u-l)/3.92 for _, _, l, u in (low, high)]
        total += x*x + y*y
        cross += 2*rho*x*y
    avg = mean((a[1]+b[1])/2 for a,b in ROWS.values())
    diff = mean(b[1]-a[1] for a,b in ROWS.values())
    return (avg, sqrt(total+cross)/(2*n)), (diff, sqrt(total-cross)/n)


if __name__ == '__main__':
    for rho in (0, .25, .5, .75):
        avg, diff = summary(rho)
        assert isclose(avg[0], -4.2875) and isclose(diff[0], -1.025)
        print(rho, 'mean and SE', avg, 'higher minus lower and SE', diff)


# Table 5 SEs for adjusted changes in hundredths, lower dose, higher dose, placebo.
ARM_SE = {1: (100,100,100), 3: (80,80,80), 4: (90,90,80), 5: (80,90,80)}


def arm_check():
    """Independent fitted arm means as a benchmark, allowing nearest-tenth rounding."""
    assert ROWS.keys() == ARM_SE.keys()
    n = len(ROWS)
    v = vmin = cross = summed = 0
    for study, (a,b,p) in ARM_SE.items():
        low, high = ROWS[study]
        summed += round(high[1]*100) - round(low[1]*100)
        v += a*a + b*b
        cross += 2*a*b
        vmin += (a-5)**2 + (b-5)**2
        print(study, 'implied contrast correlation', p*p/sqrt((a*a+p*p)*(b*b+p*p)))
    # Each of two rounded contrasts contributes at most .05 per trial.
    worst = abs(summed) + 10*n
    assert 100**2 * worst**2 < 196**2 * vmin
    diff, se = summed/(100*n), sqrt(v)/(100*n)
    print('difference, SE, interval', diff, se, diff-1.96*se, diff+1.96*se)
    print('upper bound on absolute z', worst/sqrt(vmin))
    print('common active-mean correlation at |z|=1.96', (v-(summed/1.96)**2)/cross)


if __name__ == '__main__':
    arm_check()
