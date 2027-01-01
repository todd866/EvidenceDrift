"""Reconcile the two chromosome tables in Sümer et al."""
import hashlib
from pathlib import Path
import re
import sys
import matplotlib.pyplot as plt
import numpy as np
from openpyxl import load_workbook
import pymupdf


def read(directory):
    for file, digest in [
        ('rs1.pdf', '613e6e466fd12bb215b51a431697e7d063d3ae1b0e4676902bd57023432a83c7'),
        ('rs5.xlsx', '352cc4279b45d97d3e713c2f68c5b8c48ee2154edb1040fa5dc82203d82ebebd')]:
        assert hashlib.sha256((directory/file).read_bytes()).hexdigest() == digest
    with pymupdf.open(directory/'rs1.pdf') as doc:
        raw = '\n'.join(page.get_text() for page in doc)
    pairs = re.findall(r'Chr(\d+)\s+(0\.000\d+)\s+(0\.000\d+)', raw.split(
        'Supplementary Table 7.1: Proportion')[-1].split('Inference of consanguinity')[0])
    assert [int(r[0]) for r in pairs] == list(range(1, 23)), pairs[:1]
    early = np.array(pairs, float)[:, 1:].T * 10000
    book = load_workbook(directory/'rs5.xlsx', read_only=True, data_only=True)
    records = {}
    for name, chrom, het, total, *_ in list(book['S3.1 - Heterozygosity'].values)[1:]:
        if not name:
            continue
        row = records.setdefault(name, {})
        assert chrom not in row and 0 < het < total
        row[chrom] = (het, total)
    book.close()
    assert len(records) == 27 and all(sorted(r) == list(range(1, 23)) for r in records.values())
    def extract(names):
        counts = np.array([[records[n][c] for c in range(1, 23)] for n in names])
        return counts[:, :, 0]*10000/counts[:, :, 1], counts[:, :, 1]
    modern = [n for n in records if n.startswith(('S_', 'B_'))]
    africa = [n for n in modern if n.split('_')[1].split('-')[0] in
              {'Dinka', 'Mbuti', 'Mandenka', 'Yoruba'}]
    assert len(modern) == 21 and len(africa) == 8
    return early, extract(africa), extract([n for n in modern if n not in africa]), extract(['Loschbour', 'LBK'])


def leave_one(x):
    return (x.sum(axis=1, keepdims=True)-x)/(x.shape[1]-1)


def main(directory, chart):
    early, (a, an), (b, bn), (late, ln) = read(directory)
    fig, ax = plt.subplots(figsize=(9, 4.3), layout='constrained')
    xs = np.arange(1, 23)
    for name, data, weights, color in [('African panel', a, an, '#08765c'),
                                       ('Other panel', b, bn, '#647ab8')]:
        means = data.mean(axis=1)
        pooled = (data*weights).sum(axis=1)/weights.sum(axis=1)
        print(name, len(means), 'mean range %.4f–%.4f weighted %.4f–%.4f' %
              (means.min(), means.max(), pooled.min(), pooled.max()))
        ax.fill_between(xs, data.min(axis=0), data.max(axis=0), alpha=.23, color=color, label=name)
    for label, h, color in zip(['Zlatý kůň', 'Ranis13'], early, ['#ab3926', '#332646']):
        print(label, 'mean %.4f' % h.mean(), 'below all A', sum(h < a.min(axis=0)),
              'within other', sum((h >= b.min(axis=0)) & (h <= b.max(axis=0))))
        gap = leave_one(a)-leave_one(h[None, :])
        print('min gap dropping same chromosome %.4f' % gap.min())
        ax.plot(xs, h, 'o-', color=color, label=label, ms=4, lw=1.3)
    print('Loschbour and LBK means', np.round(late.mean(axis=1), 4))
    print('LBK above Loschbour', sum(late[1] > late[0]), 'min leave-one gap',
          round(np.diff(leave_one(late), axis=0).min(), 4))
    ax.set(xticks=xs, xlabel='Autosome', ylabel='Heterozygous positions per 10,000',
           title='Two early genomes against the ranges in two present-day samples')
    ax.legend(ncol=4, loc='upper center', bbox_to_anchor=(.5, -.14), frameon=False)
    fig.savefig(chart, dpi=145)


if __name__ == '__main__':
    main(Path(sys.argv[1]), sys.argv[2])
