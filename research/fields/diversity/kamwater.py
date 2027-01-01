"""Check lake labels, age bounds and tool contrasts in the KAM 4 supplement."""
from math import comb, erf, sqrt
from pathlib import Path
import sys
import re
import pymupdf


def fisher(x,n,y,m):
    """Two-sided conditional comparison with fixed margins."""
    def weight(i):
        return comb(n,i)*comb(m,x+y-i)
    weights = [weight(i) for i in range(max(0,x+y-m),min(n,x+y)+1)]
    return sum(t for t in weights if t<=weight(x))/sum(weights)


def contrast(x,n,y,m):
    return x/n-y/m, x*(m-y)/(y*(n-x)), fisher(x,n,y,m)


def older(t,mu,sd):
    return (1+erf((mu-t)/(sqrt(2)*sd)))/2


def main(path):
    with pymupdf.open(path) as d:
        pages = [' '.join(p.get_text().split()) for p in d]
    assert len(pages)==109
    ages = []
    for lab in ['PD7','PD8']:
        context = [re.search(lab+r' KAM-4 (\w+) Lake \(US\)',pages[i])[1] for i in [49,50]]
        row = pages[50].split(lab+' KAM-4 ')[1].split(' KAM-4 ')[0]
        mu,sd = map(int,re.findall(r'(\d+) ± (\d+)',row)[-1])
        print(lab,'Table 6 and 7 lake labels, age ka',*context,mu,sd)
        ages.append((mu,sd))
    assert ages==[(168,12),(142,13)]
    print('age ka | fraction of each sand model older | independent product')
    for t in [55,59,75,90,110,125,140,150]:
        a,b = [older(t,*age) for age in ages]
        print(t,*(f'{v:.8f}' for v in [a,b,a*b]))
    assert 'D (Southeast) 44 464 25 197 730 E (South) 19 173 3 10 205' in pages[51]
    assert '25 (56.8) 9 (47.4) Rec. centrip. Levallois 2 (12.5) 6 (13.6) 3 (15.8)' in pages[55]
    assert 'total 24 16 44 19 Supplementary Table 19' in pages[55]
    assert 'Pref Lev with centrip prep. 25 38.5 Rec. centrip. Levallois 13 20.0' in pages[56]
    assert 'JSM-1 0 65 264 8 378 715' in pages[55]
    section = pages[56].split('Centrip Other Total ')[1].split(' Supplementary Table 24')[0]
    groups = ['KAM-4-C','KAM-4-D','KAM-4-E','JSM-1']
    rows = {}
    for i,name in enumerate(groups):
        raw = section.split(name+' ')[1]
        if i<3:
            raw = raw.split(groups[i+1])[0]
        counts = [int(t) for t in re.sub(r'\([^)]*\)','',raw).split()]
        # Blank first category in D and E. Blank last category in JSM.
        if i in (1,2):
            counts.insert(0,0)
        if i==3:
            counts.insert(-1,0)
        assert len(counts)==6 and sum(counts[:5])==counts[5]
        rows[name] = counts
        print(name,'uni, convergent, bidirectional, centripetal, other, total',*counts)
    print('convergent scar contrast E vs comparator: difference, odds ratio, Fisher two-sided')
    for name in [groups[1],groups[3],groups[0]]:
        for extra in [0,1]:
            a,b = rows[groups[2]],rows[name]
            print(name,14+extra,*('%.6f'%v for v in contrast(a[1],a[-1]+extra,b[1],b[-1])))
    print('centripetal comparison D vs E: difference, odds ratio, Fisher two-sided')
    for label,counts in [('cores',(25+6,44,9+3,19)),('complete flakes',(29,39,5,14))]:
        print(label,*('%.6f'%v for v in contrast(*counts)))
    print('minimum E-only added nonconvergent flakes or D-only added convergent flakes to reach equality or pass it')
    print(next(t for t in range(100) if 7*39<=3*(14+t)),next(t for t in range(100) if 7*(39+t)<=14*(3+t)))
    print("minimum joint additions, E other, D convergent",min((e+d,e,d) for e in range(78) for d in range(34) if 7*(39+d)<=(3+d)*(14+e)))
    print('collapse seven E convergent flakes into k independent events, all others distinct')
    for k in range(1,8):
        print(k,'%.6f'%fisher(k,k+7,3,39))


if __name__=='__main__':
    main(Path(sys.argv[1]))
