"""State-block comparison of discordant clinic rankings and treatment volumes."""
import csv
import hashlib
import math
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

from new_patient import AGES, discordant, read_four, uncertainty

HASH = {
    2020: '98b68dfff12f5462af425d83b239a7a5672eb56204e37dea47644a88421127a4',
    2021: 'f4e635eb1758d6b57b99a8dca959cf106e1daf0ce22154f8dc83183e5bf63ce2',
    2023: 'eefb14412df4d3dec576e1078b5b450048adabd8558024e742a58c03dc950683',
}


def volumes(root, year):
    path = root / f'growth{year}.csv'
    if hashlib.sha256(path.read_bytes()).hexdigest() != HASH[year]:
        raise ValueError('volume snapshot changed')
    out = defaultdict(dict)
    with path.open() as stream:
        for r in csv.DictReader(stream):
            if r['clinicid'] == '9999':
                continue
            group = out[r['breakout'].replace('–', '-')]
            key = r['locationabbr'], r['clinicid']
            if key in group or r['year'] != str(year) or r['questionid'] != 'Q301':
                raise ValueError('duplicate or wrong scope')
            s = r['data_value']
            if not s.isdecimal() and s != '*':
                raise ValueError('unknown count format')
            group[key] = int(s) if s.isdecimal() else 0
    if set(out) != set(AGES):
        raise ValueError('age coverage')
    return out


def compare(edges, start, end, matched):
    blocks = defaultdict(list)
    initial, final, absolute = [], [], []
    clinics = set()
    eligible = lost_r = lost_t = 0
    for r, t in edges:
        a, b = start.get(r), start.get(t)
        if r[0] != t[0] or not a or not b:
            continue
        if matched and 4 * max(a, b) > 5 * min(a, b):
            continue
        eligible += 1
        c, d = end.get(r), end.get(t)
        lost_r += int(not c)
        lost_t += int(not d)
        if not c or not d:
            continue
        clinics.update((r, t))
        initial.append(math.log(b/a))
        final.append(math.log(d/c))
        absolute.append((d-b)-(c-a))
        # uncertainty() divides by ten. Use 100 log units for its output.
        blocks[r[0]].append(1000 * (final[-1] - initial[-1]))
    counts = [eligible, lost_r, lost_t, len(initial), len(clinics), len(blocks)]
    if not initial:
        return counts + [''] * 8
    scale = lambda x: round(math.exp(x), 5)
    limits = uncertainty(list(blocks.values()))
    return counts + [scale(mean(initial)), scale(mean(final)),
                     scale(mean(final)-mean(initial)), round(mean(absolute), 3),
                     *(scale(x/100) if x != '' else '' for x in limits)]


def main(root):
    volume = {y: volumes(root, y) for y in HASH}
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow('rank_year start_year age matched eligible missing_R missing_T pairs clinics states initial_T_R final_T_R growth_ratio extra_change_T low high omit_min omit_max'.split())
    for year in (2020, 2021):
        ranks = read_four(root, year)
        for base in range(year, 2022):
            for age in AGES:
                for match in (False, True):
                    result = compare(discordant(ranks[age], 1, False),
                                     volume[base][age], volume[2023][age], match)
                    writer.writerow([year, base, age, int(match), *result])


if __name__ == '__main__':
    main(Path(sys.argv[1]))
