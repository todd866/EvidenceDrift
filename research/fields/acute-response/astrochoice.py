"""Verify S1/S2 and arithmetic on transcribed Figure 3 labels. Requires openpyxl."""

import hashlib, io, urllib.request
from fractions import Fraction
from openpyxl import load_workbook

base = "https://journals.plos.org/plosone/article/"


def get(tail, sha):
    with urllib.request.urlopen(base + tail, timeout=45) as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != sha:
        raise ValueError("source version changed")
    return raw


def sheet(n, sha):
    blob = get(
        "file?type=supplementary&id=10.1371/journal.pone.0359523.s00" + str(n), sha
    )
    w = load_workbook(io.BytesIO(blob))
    assert len(w.sheetnames) == 1
    return list(w.active.values)


a = sheet(1, "58e15dc0bed03362fba7c1d94e759d55834270fd729b0bbdbd179be0c9d693ad")
b = sheet(2, "dfa666f9eb854cfb1ca7568cfa1abf6bcefe449605b9e9dcc220783a4ac407ee")
get(
    "figure/image?size=large&id=10.1371/journal.pone.0359523.g003",
    "ea70afb87a3cd12d19d361f4e6e67c411ff0aeb37b3bca0599bde7dd8df10d2a",
)
assert a[0][0] == "celltype" and len(a) == 7
assert b[0] == ("Rank", "Algorithm", "N_Genes", "Selected_Genes")
assert [r[0] for r in b[1:]] == list(range(1, 55))
# Manual transcription. The digest pins the image, no OCR is implied.
fig = set("ITM2C SGTA IFRD1 ELOF1 PLCB1 RAB3C RAB2A ZMIZ1 C18orf32 DCTN6".split())
genes = {}
for rank, name, n, g in b[1:]:
    items = {s.strip() for s in g.split(";") if s.strip()}
    assert name not in genes and len(items) == n
    genes[name] = items
selected = genes["Lasso+CoxBoost"]
assert b[12][1:3] == ("Lasso+CoxBoost", 8)
print(
    "listed models, distinct gene sets, exact matches",
    len(genes),
    len(set(map(frozenset, genes.values()))),
    sum(v == fig for v in genes.values()),
)
print(
    "shared, figure only, table only",
    len(fig & selected),
    sorted(fig - selected),
    sorted(selected - fig),
)
assert len(fig & selected) == 6 and fig not in genes.values()
m = lambda a, b: Fraction(a + b, 200)
chosen = m(72, 67)
competitor = m(85, 58)
err = Fraction(1, 200)
assert chosen + err < competitor - err and chosen + err < Fraction(72, 100) - err
print(
    "displayed means, maximum chosen, minimum competitor",
    *[float(q) for q in [chosen, competitor, chosen + err, competitor - err]]
)
