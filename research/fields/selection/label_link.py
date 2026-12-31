"""Match S7 broad FDA vortioxetine rows to US label Table 5 by arm signatures."""
from pathlib import Path
import sys
from order import dl, extract, hashlib, openpyxl

# DailyMed set cb1e9df4-dd74-4073-9d78-bb55593dd000, section 14.
# Study: (daily dose mg, efficacy N) pairs and placebo N. Study 6 elderly.
TABLE = {
    1: ([(5, 108), (10, 100)], 105),
    2: ([(5, 139), (10, 139)], 139),
    3: ([(15, 149), (20, 151)], 158),
    4: ([(15, 145), (20, 147)], 153),
    5: ([(10, 154), (20, 148)], 155),
    6: ([(5, 155)], 145),
}


def audit(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != '1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97':
        raise ValueError('Unexpected S7 version')
    sheet = openpyxl.load_workbook(path, read_only=True, data_only=True).worksheets[0]
    data = extract(sheet)
    signatures = {('vor', str(r[1]).split('_')[0]):
                  (tuple(sorted(map(int, str(r[2]).split(';')))), r[3], r[4])
                  for r in sheet.values if r[0] == 'vortioxetine'}
    assert set(signatures) == {k for k in data if k[0] == 'vor'}
    matched = set()
    for study, (arms, placebo) in TABLE.items():
        signature = (tuple(sorted(d for d, n in arms)), sum(n for d, n in arms), placebo)
        hits = [k for k, v in signatures.items() if v == signature]
        print(study, hits)
        if len(hits) != int(study != 6) or matched.intersection(hits):
            raise ValueError('Recheck population or ambiguous match')
        matched.update(hits)
    for name, ids in [('all', set(signatures)), ('table', matched),
                      ('outside', set(signatures)-matched)]:
        print(name, sorted(ids), dl([data[k] for k in sorted(ids)])[:3])


if __name__ == '__main__':
    audit(Path(sys.argv[1]))
