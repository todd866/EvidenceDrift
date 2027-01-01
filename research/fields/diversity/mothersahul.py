"""Minimum distinct maternal paths through an isolated founder cohort."""
from math import comb
import numpy as np
from landfall import intervals, overlap

P = ('P5','P6','P7','P8','P11','P12')
METHODS = {'three':(0,1,2), 'ML':(0,), 'rho+sky':(1,2), 'constant':(4,), 'alternate':(3,)}


def floors(data, indices):
    bounds = {k:overlap([v[i] for i in indices]) for k,v in data.items()}
    if any(a>b for a,b in bounds.values()):
        raise ValueError('incompatible intervals')
    return {k:a*10 for k,(a,b) in bounds.items()}


def lines(age, low, basal=True):
    """Selected branches only. Count root M and N separately under all clocks."""
    early = lambda key: low[key] > age
    forced = [k for k in P if early(k)]
    # An already split named branch cannot contain an outside tip.
    pooled = 2*len(forced) + int(len(forced)<len(P))
    p = max(pooled, 2*int(early('P')))
    if basal and early('P'):
        p = len(P)+len(forced)
    if not early('N'):
        raise ValueError('need earlier basal N split for this calculation')
    n = p + 2 + early('S') + early('O')
    # One Australian M14 path. M15 and M16 may share a stem at entry.
    if not early('M'):
        raise ValueError('need earlier basal M split for this calculation')
    m = 2 + early("M15'16")
    return n+m, p, n-p, m, forced


def transition(n):
    """Row j gives distinct mothers of j draws from n equally likely mothers."""
    prob = np.zeros((n+1,n+1))
    prob[0,0] = 1
    used = np.arange(n+1)/n
    for j in range(1,n+1):
        prob[j] = prob[j-1]*used
        prob[j,1:] += prob[j-1,:-1]*(1-used[:-1])
    return prob


def survive(n,gens):
    step = transition(n)
    v = np.eye(n+1)[-1]
    for _ in range(gens):
        v = v @ step
    return v


def renewal(n, newcomers, before=5, after=5):
    """Replace random slots after 'before' steps. Rows count originals, columns later arrivals."""
    out = np.zeros((n+1,newcomers+1))
    prior = np.linalg.matrix_power(transition(n),before)
    for paths,prob in enumerate(survive(n,after)):
        for later in range(min(paths,newcomers)+1):
            chance = comb(newcomers,later)*comb(n-newcomers,paths-later)/comb(n,paths)
            out[:,later] += prob*chance*prior[paths-later]
    return out


def main():
    data = intervals()
    pulse = 46580+98*29
    print('years BP | method | basal total | pooled total | basal P | S+O | selected M | forced P splits')
    for age in [50500,pulse,47000,45000,43000]:
        for method,idx in METHODS.items():
            low = floors(data,idx)
            if min(low['N'],low['M'])<=age:
                print(age,method,'parent condition unresolved')
                continue
            total,p,n,m,forced = lines(age,low)
            print(age,method,total,lines(age,low,False)[0],p,n,m,','.join(forced) or '-')
    low = floors(data,METHODS['three'])
    print('older than pulse endpoint by years',[(k,low[k]-pulse) for k in P+('S',"M15'16") if low[k]>pulse])
    cuts = sorted({lines(pulse,low)[0],lines(pulse,low,False)[0],
                   lines(pulse,floors(data,METHODS['rho+sky']))[0]})
    print('pool generations expected paths | probability at least',*cuts)
    for n in (15,30,65,130,260):
        for g in (1,5,10,20):
            v = survive(n,g)
            print(n,g,f'{v@np.arange(n+1):.2f}',*(f'{v[c:].sum():.7f}' for c in cuts))


    print('65 slots, 5+5 generations | replacements | P(original>=14) | P(all>=14) | expected later paths')
    for count in (0,5,10,20,30,65):
        joint = renewal(65,count)
        first,later = np.indices(joint.shape)
        print(count,*(f'{x:.7f}' for x in (joint[first>=14].sum(),joint[first+later>=14].sum(),(later*joint).sum())))


if __name__ == '__main__':
    main()
