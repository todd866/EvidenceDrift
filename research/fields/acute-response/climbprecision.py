"""Screen two-decimal RevMan SMD intervals, one independent contrast per sample.
Manual inputs from doi:10.1002/pmrj.12891, results for Figures 2, 3 and 4.
Each tuple gives N, estimate, lower and upper (last three in hundredths).
"""
from math import ceil, erfc, sqrt
from fractions import Fraction

rows = {'physical': (143,37,23,52), 'mental': (255,-11,-31,9),
        'social': (255,-19,-49,11)}

def screen(n, est, lo, hi):
    assert n > 0 and lo < est < hi
    # Max full width after rounding endpoints, expressed in hundredths.
    width = hi-lo+1
    # Use 1.95996 rounded DOWN for a conservative screening lower bound.
    z = Fraction(195996,100000)
    required = ceil((400*z/width)**2)
    # Smallest two-sided normal p allowed by independent rounding envelopes.
    # Optimizing estimate and width separately only makes this more generous.
    zmax = (2*abs(est)+1)*float(z)/(hi-lo-1)
    return required, 4*float(z)/sqrt(n), erfc(zmax/sqrt(2))

if __name__ == '__main__':
    for name,row in rows.items():
        need,floor,pmin = screen(*row)
        print(name,'full width floor',round(floor,4),'minimum N',need,
              'flag',need>row[0],'CI-based p floor',round(pmin,5),
              'N-based p floor',round(erfc((abs(row[1])+.5)*sqrt(row[0])/(200*sqrt(2))),5))
    assert 47+133+28+47 == rows['mental'][0]
    assert screen(*rows['mental'])[2] > .24
    assert screen(*rows['social'])[0] <= 255
    # Balanced groups of 50, null effect, 95% CI about [-.39,.39].
    assert screen(100,0,-39,39)[0] <= 100
    assert screen(100,0,-38,38)[0] > 100
