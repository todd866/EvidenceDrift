"""Exploratory baseline size check without conditioning on follow-up."""
import csv
import sys
from pathlib import Path
from clinic_growth import AGES, discordant, read_four, volumes, uncertainty
from collections import defaultdict


def main(root):
    w = csv.writer(sys.stdout, lineterminator='\n')
    w.writerow('year age gap_tenths pairs larger_T larger_R ties states pct_T low high omit_min omit_max'.split())
    for year in (2020, 2021, 2023):
        rates, counts = read_four(root, year), volumes(root, year)
        for age in AGES:
            v = counts[age]
            for gap in (1, 50):
                blocks = defaultdict(list)
                ties = 0
                for r, t in discordant(rates[age], gap, False):
                    if r[0] != t[0] or not v.get(r) or not v.get(t):
                        continue
                    if v[t] == v[r]:
                        ties += 1
                    else:
                        blocks[t[0]].append(1000 * int(v[t] > v[r]))
                n = sum(map(len, blocks.values()))
                wins = sum(map(sum, blocks.values())) // 1000
                w.writerow([year, age, gap, n+ties, wins, n-wins, ties, len(blocks),
                            round(100*wins/n, 2) if n else '', *uncertainty(list(blocks.values()))])


if __name__ == '__main__':
    main(Path(sys.argv[1]))
