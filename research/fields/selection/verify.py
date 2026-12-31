"""Check all six cells per cohort from Turner 2022 S1 Data, trial as unit."""
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path
import sys
import pandas as pd

URL = "https://journals.plos.org/plosmedicine/article/file?type=supplementary&id=10.1371/journal.pmed.1003886.s012"
DIGEST = "dc3716515b0fb74141be578ff299cf502577c03805717031b0cc20f103ba272d"


def check(path):
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("S1 snapshot changed")
    data = pd.read_stata(path)
    counts = Counter()
    seen = set()
    for r in data.itertuples():
        key = (r.drug, r.trial_num)
        if key in seen:
            raise ValueError(key)
        seen.add(key)
        a, b = r.fda_pos_neg, r.jo_otcm_w_unpub
        if r.tparent != int(a == b) or r.published != int(b != "unpublished"):
            raise ValueError(key)
        counts[r.cohort_txt.lower(), a, b] += 1
    with Path(__file__).with_name("results.tsv").open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    expected = Counter()
    for row in rows:
        for a, cols in [("positive", ("pp", "pn", "missingP")), ("negative", ("np", "nn", "missingN"))]:
            for b, col in zip(("positive", "negative", "unpublished"), cols):
                expected[row["id"], a, b] = int(row[col])
    if counts != expected or len(seen) != 104:
        raise ValueError(counts)
    print("104 trial keys, agreement labels and both six-cell tables verified")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
