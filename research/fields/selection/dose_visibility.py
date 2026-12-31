"""Compare narrow-eligible trial identities with every same-size within-drug subset."""
from itertools import combinations
from pathlib import Path
import sys
from order import DRUGS, PAIR, SPLIT, dl, extract, hashlib, openpyxl


def decompose(broad, narrow, drug):
    """Hold IDs fixed, average both update orders for g and SE, refitting tau."""
    ids = sorted(k for k in narrow if k[0] == drug)
    def pool(g, se):
        return dl([(g[k][0], se[k][1]) for k in ids])[0]

    start, end = pool(broad, broad), pool(narrow, narrow)
    g_first, se_first = pool(narrow, broad), pool(broad, narrow)
    effect = ((g_first-start) + (end-se_first))/2
    precision = ((se_first-start) + (end-g_first))/2
    assert abs(start + effect + precision - end) < 1e-12
    changed = [k[1] for k in ids if broad[k] != narrow[k]]
    return changed, (start, end, effect, precision)


def audit(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != '1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97':
        raise ValueError('Unexpected S7 version')
    f, j, fn, jn = map(extract, openpyxl.load_workbook(path, data_only=True, read_only=True))
    visible = (set(j) - {PAIR}) | set(SPLIT)
    assert set(fn) == set(jn) <= visible <= set(f)
    assert set(j)-set(f) == {PAIR} and len(visible) == 24
    for drug in DRUGS:
        all_ids = sorted(k for k in f if k[0] == drug)
        chosen = sorted(set(all_ids) & set(fn))
        others = set(all_ids) - set(chosen)

        def mean(ids):
            return dl([f[k] for k in ids])[0]

        target = mean(chosen)
        candidates = [mean(ids) for ids in combinations(all_ids, len(chosen))]
        print(drug, len(others & visible), len(others), len(chosen),
              *(round(x, 5) for x in (mean(all_ids), target, min(candidates), max(candidates))),
              sum(x >= target-1e-12 for x in candidates), len(candidates))

    print("source drug changed_ids fixed_ids_g narrow_g effect_component SE_component")
    for source, broad, narrow in [('FDA', f, fn), ('journal', j, jn)]:
        for drug in DRUGS:
            changed, values = decompose(broad, narrow, drug)
            print(source, drug, changed, *(round(v, 6) for v in values))


if __name__ == '__main__':
    print('drug visible_other total_other narrow all_g chosen_g min max at_least_chosen total')
    audit(Path(sys.argv[1]))
