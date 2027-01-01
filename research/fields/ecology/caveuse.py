"""El Harhoura 2. Compare recovery of diagnostic remains across sampling frames."""
from hashlib import sha256
from math import comb
from pathlib import Path
import sys
import pymupdf

PIN = "b9135cc95db4922b23997377627cd861ea2f31d95719a166570dcdb66e6455ee"


def extract(path):
    data = Path(path).read_bytes()
    if sha256(data).hexdigest() != PIN:
        raise ValueError("unexpected source edition")
    out = {}
    with pymupdf.open(stream=data, filetype="pdf") as book:
        # First four rows are bear, leopard, lion, spotted hyena.
        # None denotes an unlisted row. Blank cells count as zero reported.
        for page, labels, x0, dx, ys in [
            (37, "3 4a 4b 5 6 7 8 9 10 11", 275, 30,
             [79, 87, None, 120, 128, 279, 414, 422, 463]),
            (38, "2 rear2 rear3", 428, 52,
             [None, 68, 75, 106, 113, 280, 424, 431, 469])
        ]:
            words = book[page].get_text("words")
            for j, label in enumerate(labels.split()):
                def cell(y):
                    if y is None:
                        return 0
                    hits = [int(w[4]) for w in words if w[4].isdigit()
                            and abs(w[1]-y) < 2 and abs(w[0]-x0-j*dx) < 9]
                    if len(hits) > 1:
                        raise ValueError((label, y, hits))
                    return sum(hits)
                out[label] = tuple(map(cell, ys))
    return out


def miss(n, k, m):
    """Exact probability of no hits drawing m of n without replacement."""
    if not (0 <= k <= n and 0 <= m <= n):
        raise ValueError("invalid draw")
    return comb(n-k, m)/comb(n, m)


def pool(rows, labels):
    return tuple(map(sum, zip(*(rows[key] for key in labels.split()))))


def frames(row):
    bear, leopard, lion, hyena, dogs, ant, mam, ind, total = row
    big = bear + leopard + lion + hyena
    return {"all": total, "trim": total-mam-ind, "ant+large": ant+big,
            "canid+large": dogs+big}


def report(rows):
    print("layer bear leopard lion hyena canid antilopinae mamm_ind ind total")
    for label, row in rows.items():
        print(label, *row)
    target = frames(pool(rows, "8 9"))
    print("reference | frame N K draw P(zero) first_draw_P<=.05")
    for labels in ("2 3 4a", "3 4a", "2 3 4a rear2 rear3", "2 3 4a 4b 5 6 7"):
        row = pool(rows, labels)
        k = sum(row[:4])
        for frame, n in frames(row).items():
            m = target[frame]
            lo, hi = 0, n
            while hi-lo > 1:
                mid = (lo+hi)//2
                if miss(n, k, mid) <= .05:
                    hi = mid
                else:
                    lo = mid
            print(labels, "|", frame, n, k, m, f"{miss(n,k,m):.4f}", hi)
    print("conditional on 504 items, compatible integer counts")
    for tenths in (401, 46, 32, 2, 24):
        print(tenths/10, [x for x in range(505)
                         if abs(1000*x-504*tenths)*2 < 504])


if __name__ == "__main__":
    report(extract(sys.argv[1]))
