"""Measure regional departures from a common straight path in Table 4."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

REGIONS = ('Cranium','Face','Eye','Nose','Mouth')


def read(path):
    doc = ET.parse(path)
    def table(i):
        return [[''.join(c.itertext()).strip() for c in r]
                for r in doc.find(f".//table-wrap[@id='Tab{i}']").iter('tr')]
    rows = table(1)[2:]
    counts = [(sum(int(r[j]) for r in rows[:-1]), int(rows[-1][j])) for j in (1,6)]
    data = {'Male': {}, 'Female': {}}
    for region,sex,*v in table(4)[1:]:
        if region:
            name = region
        data[sex][name] = [Q(x) for x in v] + [Q(100)]
    if any(tuple(row) != REGIONS for row in data.values()):
        raise ValueError('check region order')
    return counts,data


def progress(a,b,c):
    return (b-a)/(c-a)


def envelope(a,b,c):
    vals = [progress(a+x,b+y,c+z) for x,y,z in product((-Q(1,20),Q(1,20)), repeat=3)]
    return min(vals),max(vals)


def fit(rows, omit=None):
    v = [(b-a,c-a) for name,(a,b,c) in rows.items() if name != omit]
    return sum(x*y for x,y in v)/sum(y*y for x,y in v)


def analyse(data):
    graph = []
    for sex,seq in data.items():
        rows = {name:v[1:4] for name,v in seq.items()}
        f = fit(rows)
        print('%s pooled %.4f' % (sex,f))
        print('region fraction rounding_min max residual_pp held_out_pp adult_anchor_fraction')
        for name,(a,b,c) in rows.items():
            frac = progress(a,b,c)
            lo,hi = envelope(a,b,c)
            other = fit(rows,name)
            print('%s %.4f %.4f %.4f %+.3f %+.3f %.4f' %
                  (name,frac,lo,hi,b-a-f*(c-a),b-a-other*(c-a),progress(a,b,100)))
            graph.append((name,sex,float(frac),float(lo),float(hi)))
    return graph


def plot(graph,path):
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="428" viewBox="0 0 800 428">',
             '<rect width="800" height="428" fill="#fafaf7"/>',
             '<g font-family="sans-serif" fill="#142c40">']
    def label(x,y,t,size=15):
        lines.append(f'<text x="{x}" y="{y}" font-size="{size}">{t}</text>')
    label(26,35,'How far through the observed change by ages 13–15?',23)
    label(26,61,'Each region starts at its 7–12 mean and reaches 100% at its 16–18 mean.')
    def pos(f):
        return round(155+(f-.5)*810,2)
    for i in range(50,121,10):
        x = pos(i/100)
        lines.append(f'<path d="M{x} 98v268" stroke="{"#526371" if i==100 else "#d7dede"}"/>')
        label(x-15,90,str(i)+'%',13)
    for i,n in enumerate(REGIONS):
        label(25,133+54*i,n,17)
    for n,s,f,l,h in graph:
        y = 120+REGIONS.index(n)*54+(18 if s=='Female' else 0)
        color = '#b14713' if s=='Female' else '#006780'
        lines.append(f'<path d="M{pos(l)} {y}H{pos(h)}" stroke="{color}" stroke-width="3"/>')
        lines.append(f'<circle cx="{pos(f)}" cy="{y}" r="5" fill="{color}"/>')
        label(pos(h)+8,y+5,('F' if s=='Female' else 'M')+f' {100*f:.1f}%',13)
    label(25,389,'M  Male    F  Female     Lines show rounding only. Values above 100% exceed the later mean.',14)
    label(25,412,'Kesterke et al. (2016), Table 4   ·   Cross-sectional group averages',13)
    Path(path).write_text('\n'.join(lines+['</g></svg>','']))


if __name__ == '__main__':
    counts,data = read(sys.argv[1])
    print('Table 1 (band sum, total), male then female',counts)
    plot(analyse(data),sys.argv[2])
