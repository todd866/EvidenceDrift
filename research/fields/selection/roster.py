"""Crosswalk 2008 Appendix C to 2022 S1, keeping the pooled unit explicit."""
from pathlib import Path
import sys
import pandas as pd
from verify import check

# Each space-delimited token is one Table C estimate in printed order.
# Plus joins two studies. Severity distinguishes the two study-62 samples.
TABLE_C = {
    'bupropion_SR': '203 205 212',
    'citalopram': '85A 91206 86141 89303 89306',
    'duloxetine': 'HMAT-B HMAY-A HMBH-A HMBH-B HMAQ-A HMAY-B HMAQ-B HMAT-A',
    'escitalopram': '99001 99003 SCT-MD-01 SCT-MD-02',
    'fluoxetine': '19 27 62_moderate 62_mild 25',
    'mirtazapine': '003-020/3220 003-002 003-022/3220 003-023/3220 003-024/3220 85027 84023 003-021/3220 003-003 003-008',
    'nefazodone': '03AOA-003 03AOA-004B CN104-005 CN104-006 030A2-007 03AOA-004A',
    'paroxetine': '02-001 02-002 02-004 03-001 03-004 03-005 03-006 03-002 03-003 02-003 01-001 07 09 UK-06 UK-09 UK-12',
    'paroxetine_CR': '487 448+449',
    'sertraline': '104 103 315 101 310',
    'venlafaxine': '600A-203 600A-206 600A-301 600A-302 600A-303 600A-313',
    'venlafaxine_XR': '208 209 367',
}


def reconcile(path):
    check(path)
    groups = [(drug, token.split('+')) for drug, ids in TABLE_C.items() for token in ids.split()]
    keys = [(d, t) for d, group in groups for t in group]
    if len(groups) != 73 or len(set(keys)) != 74 or len(keys) != 74:
        raise ValueError('Unexpected estimate or trial count')
    aliases = {('paroxetine','7'):'07', ('paroxetine','9'):'09',
               ('fluoxetine','62-a (mild)'):'62_mild',
               ('fluoxetine','62-b (moderate)'):'62_moderate'}
    rows = pd.read_stata(path)
    labels = {}
    for row in rows[rows.cohort_txt == 'Older'].itertuples():
        drug, code = row.drug, str(row.trial_num)
        key = drug, aliases.get((drug,code),code)
        if key in labels:
            raise ValueError(key)
        labels[key] = row.fda_pos_neg, row.jo_otcm_w_unpub
    if set(keys) != set(labels):
        raise ValueError(set(keys) ^ set(labels))
    by_number = dict(enumerate(keys, 1))
    if [by_number[23], by_number[24]] != [('fluoxetine','62_moderate'), ('fluoxetine','62_mild')]:
        raise ValueError('Review Table C order')
    print('73 estimates cover 74 distinct matched trial keys')
    for number in (23,24,59,60):
        print(number, by_number[number], labels[by_number[number]])
    print('Published nonpositive on both axes:', sorted(k for k,v in labels.items() if v == ('negative','negative')))


if __name__ == '__main__':
    reconcile(Path(sys.argv[1]))
