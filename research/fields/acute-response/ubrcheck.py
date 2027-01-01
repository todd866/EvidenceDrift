"""Read published protein contrasts only. Python 3 with openpyxl."""

from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from io import BytesIO
import openpyxl

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10414761.1/NIHMS1918576-supplement-MMC1.xlsx"
cache = Path("mm1.xlsx")
data = cache.read_bytes() if cache.exists() else urlopen(url, timeout=120).read()
if (
    sha256(data).hexdigest()
    != "6e46fa0cb3023173a3643e95ce0360c44cfabb0ed737e9a05f70473dad552340"
):
    raise ValueError("Table S1 changed")
book = openpyxl.load_workbook(BytesIO(data), read_only=True, data_only=True)


def read(tag):
    rows = book[f"Assoc_test_{tag}_protein"].values
    header = next(rows)
    gene = 1 if tag in ("FFPE", "FFPE_valid") else 0
    print(tag, header[gene])
    cols = [header.index(k) for k in ("FC_sen", "p.val_sen", "FDR_sen")]
    result = {}
    for r in rows:
        key = r[gene]
        if key:
            result[key] = None if key in result else tuple(r[i] for i in cols)
    print(tag, result["UBR5"])
    return {
        k: v
        for k, v in result.items()
        if v and isinstance(v[0], (float, int)) and v[0] > 0 and v[0] != 1
    }


disc, full, ind, val, os = map(
    read, ["FFPE", "Frozen(all)", "Frozen(NOV)", "FFPE_valid", "CPTAC-2016"]
)
for g in ("TGM2", "CARMIL1", "CCDC167", "TPMT"):
    print(g, disc[g][0])
genes = full.keys() & ind.keys()


def flip(g):
    return (full[g][0] - 1) * (ind[g][0] - 1) < 0


for group in [
    genes,
    {g for g in genes if full[g][1] < 0.05},
    {g for g in genes if full[g][2] < 0.05},
]:
    print(len(group), sum(map(flip, group)))
