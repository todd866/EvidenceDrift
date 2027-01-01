"""Sensitivity of early genome contrasts to removing homozygous segments."""
from pathlib import Path
import re
import sys
import matplotlib.pyplot as plt
import numpy as np
from openpyxl import load_workbook
import pymupdf
from earlydiv import read


def upper(rate, fraction):
    if not 0 <= fraction < 1:
        raise ValueError(fraction)
    return rate / (1 - fraction)


def tables(directory):
    with pymupdf.open(directory/'rs1.pdf') as doc:
        raw = ' '.join(' '.join(p.get_text() for p in doc).split())
    weights = []
    for i in [1, 2]:
        body = raw.split(f'Supplementary Table 5.{i}: Transition')[1]
        rows = re.findall(r'Chr(\d+) [\d.]+ ([\d,.]+) ', body)[:22]
        assert [int(r[0]) for r in rows] == list(range(1, 23))
        weights.append([int(re.sub('[.,]', '', n)) for c, n in rows])
    fixed = raw.split('Supplementary Table 7.2: Amount')[1].split('Supplementary Table 7.3:')[0]
    maps = raw.split('Supplementary Table 7.3: Amount')[1]
    def fields(text, name, n):
        return list(map(float, text.split(name+' ')[1].split()[:n]))
    book = load_workbook(directory/'rs5.xlsx', read_only=True, data_only=True)
    names = ['Ranis13', 'Zlatý kůň', 'Ust’-Ishim', 'Loschbour', 'LBK',
             'Vindija', 'Chagyrskaya', 'Altai', 'Denisova']
    results = {}
    for name, sheet in zip(names, book.worksheets[1:], strict=True):
        rows = list(sheet.values)
        assert rows[1][4] == 'Length (in cM)'
        vals = np.array([r[:7] for r in rows[2:] if r[0]], float)
        aa = fields(maps, name, 8)
        f = fields(fixed, name, 5)
        results[name] = (f, aa, vals)
    book.close()
    return np.array(weights), results


def main(directory, chart):
    early, (a, an), *_ = read(directory)
    counts, records = tables(directory)
    print('Rows | AA published long/all cM | workbook E long/all | G long/all')
    for name, (_, aa, vals) in records.items():
        print(name, len(vals), *aa[2:4], *[round(float(x[x > c].sum()), 3)
              for x in (vals[:, 4], vals[:, 6]) for c in (12, 4)])
    target = np.min((a*an).sum(axis=1)/an.sum(axis=1))
    print('lowest site-weighted panel rate', round(target, 5))
    fig, ax = plt.subplots(figsize=(8, 4), layout='constrained')
    for name, h, n, color in zip(['Zlatý kůň', 'Ranis13'], early, counts, ['#ab3926', '#234d85']):
        f, aa, vals = records[name]
        fractions = np.array([f[1], aa[1], aa[5]]) / 100
        print(name, 'Table 5 sites', n.sum(), 'Table 7.2 Mb', f[4])
        retained = (f[4]-.5)*1e6*(1-max(fractions)-.0005)
        print('nested mask stress', round(n.sum()/retained*np.average(h, weights=n), 4))
        print('fractions fixed AA deCODE', fractions, 'workbook D Mb', vals[:, 3].sum()/1e6)
        for label, w in [('equal', np.ones(22)), ('table5', n), *[('reference', x) for x in an]]:
            rate = np.average(h, weights=w)
            print(label, 'rate %.4f, required %.2f%%, ceilings' % (rate, 100*(1-rate/target)),
                  *[round(float(upper(rate, v)), 4) for v in fractions])
        x = np.arange(0, .281, .001)
        rate = np.average(h, weights=n)
        ax.plot(100*x, rate/(1-x), color=color, label=name)
        ax.scatter(100*fractions, rate/(1-fractions), color=color, zorder=3)
    ax.axhline(target, color='#33745b', ls='--', label='Lowest African panel rate')
    ax.set(xlabel='Fraction of sites excluded (%)', ylabel='Differences per 10,000 retained sites',
           title='Ceiling if every excluded site is homozygous')
    ax.legend(frameon=False)
    fig.savefig(chart, dpi=145)


if __name__ == '__main__':
    main(Path(sys.argv[1]), sys.argv[2])
