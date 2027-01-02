"""Public aggregate arithmetic. Figure 4 point labels manually transcribed."""
import re
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction as F

RATES = tuple(map(F, ('7.5', '15.1', '15.6')))


def extract(root):
    caption = ''.join(root.find(".//fig[@id='F4']").itertext())
    if '483 incident diabetes diagnoses, 481' not in caption:
        raise ValueError('Check Figure 4')
    ratios = [int(x) for p in root.iter('p') for x in
              re.findall(r'(\d+)-times greater at', ''.join(p.itertext()))]
    if ratios != [26, 12, 5]:
        raise ValueError('Check Discussion')
    rows = [[''.join(c.itertext()) for c in r] for r in root.iter('tr')]
    if not any('Top End (n=2095)' in r for r in rows):
        raise ValueError('Check denominator')
    row, = [r for r in rows if r and '<7.0%' in r[0]]
    return ratios, row[1:4]


def bounds(rate, ratio):
    return ((rate-F(1,20))/(ratio+F(1,2)), (rate+F(1,20))/(ratio-F(1,2)))


def report(root):
    ratios, cells = extract(root)
    national = [v/q for v, q in zip(RATES, ratios)]
    print('age NT ratio implied_national difference national_rounding_range')
    for age, v, q, n in zip((20,30,40), RATES, ratios, national):
        lo, hi = bounds(v, q)
        print('%ds %.1f %d %.3f %.3f %.3f-%.3f' % (age, v, q, n, v-n, lo, hi))
    for label, series in [('NT', RATES), ('implied national', national)]:
        print('%s 40s/20s %.3f absolute change %.3f' %
              (label, series[-1]/series[0], series[-1]-series[0]))
    total, central, top = [int(c.split()[0]) for c in cells]
    print('Table 1', *cells, 'residual', total-central-top,
          'Top End %.1f%%' % (100*top/2095))


if __name__ == '__main__':
    report(ET.parse(sys.argv[1]))
