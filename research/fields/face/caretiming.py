"""Public group summaries from Johnson et al., ages 30 months to 12 years."""
from fractions import Fraction as F
from math import sqrt
import sys
import xml.etree.ElementTree as ET

NAMES = ('height','weight','head')
AGES = ('30m','42m','8y','12y')


def read(path):
    tab = ET.parse(path).find(".//table-wrap[@id='T1']")
    rows = [[' '.join(''.join(c.itertext()).replace('−','-').split()) for c in r]
            for r in tab.iter('tr')]
    if rows[1][2::2] != ['Baseline','30 mo','42 mo','8 y','12 y']:
        raise ValueError('check waves')
    gaps,widths = [],[]
    for i,name in zip((2,6,10),('Length or height','Weight','Head circumference')):
        if rows[i][:2] != [name,'Institutionalized group'] or rows[i+2][0]!='Foster care group':
            raise ValueError(name)
        arms = [[F(x) for x in rows[j][-10::2]] for j in (i,i+2)]
        gaps.append([b-a for a,b in zip(*arms)])
        widths.append([])
        for j in (i+1,i+3):
            lo,hi = map(F,rows[j][-6].strip('[]').split(','))
            widths[-1].append((hi-lo)/2)
    return gaps,widths


def certificate(gaps,change=False):
    data = [[x-(r[0] if change else 0) for x in r[1:]] for r in gaps]
    a,c = data[0][:2]
    b,d = data[1][:2]
    e = (b*c-a*d)/(a+b+c+d)
    if not 0 < e < min(a,b,c,d):
        raise ValueError('requires positive four-cell bound')
    k = (b-e)/(a+e)
    # Choose feasible remaining amplitudes and head loading, verify all cells.
    x = [a+e,c-e]+([F('.56'),F('.40')] if change else [F('.64'),F('.46')])
    loads = [F(1),k,F('.40') if change else F('.47')]
    pred = [[w*z for z in x] for w in loads]
    error = max(abs(v-y) for r,s in zip(data,pred) for v,y in zip(r,s))
    if error!=e:
        raise ValueError('lower bound not attained by witness')
    return e,loads,pred


def sensitivity(widths,rho):
    # Approximate 95% half-width of difference of independent-arm contrasts.
    return sqrt(sum(float(h*h+c*c-2*rho*h*c) for h,c in zip(widths[0],widths[2])))


def report(path):
    gaps,widths = read(path)
    print('foster minus usual, reference z units: baseline',*AGES)
    for name,row in zip(NAMES,gaps):
        print(name,*['%+.2f'%v for v in row])
    for change in (False,True):
        e,loads,pred = certificate(gaps,change)
        print('baseline subtracted',change,'minimax',e,'%.6f'%e,'loadings',*loads)
        for name,row in zip(NAMES,pred):
            print(name,*['%.5f'%v for v in row])
    gap = float(gaps[0][2]-gaps[2][2])
    print('42m height minus head sensitivity: rho, lower, upper')
    for rho in (-1,0,F(1,2),F(4,5),1):
        half = sensitivity(widths,rho)
        print('%+.1f %+.4f %+.4f'%(rho,gap-half,gap+half))


def plot(gaps,path):
    from pathlib import Path
    _,_,pred = certificate(gaps)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="365" viewBox="0 0 900 365">',
             '<rect width="900" height="365" fill="#fafaf8"/>',
             '<g font-family="sans-serif" fill="#173249">']
    def label(x,y,t,z=14):
        parts.append(f'<text x="{x}" y="{y}" font-size="{z}">{t}</text>')
    label(27,34,'How closely can one response curve match three outcomes?',23)
    label(27,61,'Foster care minus care as usual, in reference standard deviations')
    for i,(r,p) in enumerate(zip(gaps,pred)):
        x = 56+290*i
        label(x,98,['Height','Weight','Head circumference'][i],17)
        for t in (0,.3,.6,.9):
            y = int(263-160*t)
            label(x-28,y+4,f'{t:.1f}',12)
            parts.append(f'<path d="M{x} {y}h230" stroke="#d4dfe2"/>')
        for j,age in enumerate(AGES):
            label(x+12+j*64,282,age,12)
        for series,color,dash in ((p,'#bb501b','6 4'),(r[1:],'#036573','none')):
            points = [(x+24+j*64,263-160*float(v)) for j,v in enumerate(series)]
            line = ' '.join(f'{a},{b:.2f}' for a,b in points)
            parts.append(f'<polyline points="{line}" fill="none" stroke="{color}" stroke-width="2.4" stroke-dasharray="{dash}"/>')
            if dash=='none':
                for a,b in points:
                    parts.append(f'<circle cx="{a}" cy="{b:.2f}" r="4" fill="{color}"/>')
    label(27,317,'Solid dots show published contrasts. Dashed lines show one shared profile scaled for each outcome.')
    label(27,342,'Visits are equally spaced here. Actual time intervals differ. Group means only. Johnson et al., Table.',13)
    Path(path).write_text('\n'.join(parts+['</g></svg>','']))


if __name__ == '__main__':
    report(sys.argv[1])
    plot(read(sys.argv[1])[0],sys.argv[2])
