"""Reanalyse published model summaries only. Sources and interpretation in KILIFI.md."""

from io import BytesIO
from hashlib import sha256
from subprocess import check_output
from fractions import Fraction
import openpyxl

PAPER = "https://pmc-oa-opendata.s3.amazonaws.com/PMC7292641.1/aaz0183_Tables_S1_to_S10.xlsx"
SHELL = "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0256761.s005&type=supplementary"
MOTA = "Ethiopia_4500BP"
NY = "Kenya_Nyarindi_3500BP"
L = "Levant_ChL"
P = "Kenya_400BP"
ISLANDS = ("Tanzania_Pemba_1400BP", "Tanzania_Zanzibar_1300BP")


def book(url, digest):
    raw = check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "120", url])
    assert sha256(raw).hexdigest() == digest
    return openpyxl.load_workbook(BytesIO(raw), read_only=True, data_only=True)


def read(rows):
    models = {}
    for i, r in enumerate(rows, 1):
        if i < 5 or r[0] is None:
            continue
        if r[0] not in (
            P,
            *ISLANDS,
            NY,
            "Kenya_LukenyaHill_3500BP",
            "Tanzania_Luxmanda_3100BP",
            "Kenya_HyraxHill_2300BP",
            "Kenya_MoloCave_1500BP",
            "Kenya_Kakapel_900BP",
        ):
            continue
        src = tuple(x for x in r[3:6] if x != "-")
        assert len(src) == r[1] and (r[0], src) not in models
        if len(src) > 1:
            assert abs(sum(r[6:9]) - 1) < 0.002
        models[r[0], src] = (i, r[2], r[7], r[10])
    return models


def assess(rec, alpha=0.05):
    _, p, b, se = rec
    if p < alpha:
        return "low fit p"
    if b is None:
        return "one source"
    if not 0 <= b <= 1:
        return "outside"
    return "positive lower limit" if b - 1.96 * se > 0 else "includes zero"


def delta(a, b):
    # Sharp endpoints for the SD of a difference given two SDs.
    return tuple(round(x, 6) for x in (a[2] - b[2], abs(a[3] - b[3]), a[3] + b[3]))


def display(rec):
    i, p, b, se = rec
    bounds = (
        "-"
        if b is None
        else f"{100 * b:.1f} ({100 * se:.1f}) [{100 * (b - 1.96 * se):.2f}, {100 * (b + 1.96 * se):.2f}]"
    )
    print(i, p, bounds, assess(rec))


def contexts(rows):
    return sum(1 for r in rows if str(r[1]).strip().upper().startswith("403"))


def run():
    data = book(
        PAPER, "48b46b148a29a86b223aaf380c0d974de41a8fe7b34df6a9518fe172946e158c"
    )
    models = read(data["Table S3"].values)
    for target in (P, *ISLANDS):
        ref = L if target == P else "South_Africa_2000BP"
        print(target, ref, "row p percent (SE) approximate interval")
        one = models[target, (MOTA,)]
        a, b = [models[target, (src, ref)] for src in (MOTA, NY)]
        for rec in (one, a, b):
            display(rec)
        print("coefficient difference and possible SE range", delta(a, b))
    print("Nyarindi versus Mota alone and with southern proxy")
    display(models[NY, (MOTA,)])
    display(models[NY, (MOTA, "South_Africa_2000BP")])
    print("same references as primary Panga comparison")
    base = models[P, (MOTA, L)]
    for (target, src), rec in models.items():
        if target != P and src == (MOTA, L):
            print(target, delta(rec, base))
            display(rec)
    print("different companion reference, western Kenya")
    display(models["Kenya_Kakapel_900BP", (L, "Dinka")])
    a, b = [Fraction(str(models[P, (x, L)][2])) for x in (MOTA, NY)]
    print("hypothetical baseline shift", (a - b) / (1 - b))
    shell = book(
        SHELL, "37937cc3a036856496e9e0a9b18180fd6e63a70d86f1ae1b610b59b8dbe328be"
    )
    rows = [r for r in list(shell.active.values)[1:] if r[0] is not None]
    print("S1 listed contexts and 403 prefix matches", len(rows), contexts(rows))


if __name__ == "__main__":
    run()
