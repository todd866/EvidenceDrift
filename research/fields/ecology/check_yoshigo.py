"""Optional local audit from two exact PDF versions. Prints only summaries."""

import hashlib, sys, re
from pathlib import Path
from statistics import correlation, mean
import pymupdf
from yoshigo import TOTAL, HIGH


def read(path, digest):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    with pymupdf.open(path) as doc:
        return [s.strip() for page in doc for s in page.get_text().splitlines()]


def moments(g):
    e = [r[1] for r in g]
    a, b, c = ([r[k] for r in g if r[2] is not None] for k in (1, 2, 3))
    return (
        len(e),
        sum(e),
        sum(x * x for x in e),
        len(a),
        sum(a),
        sum(b),
        sum(c),
        sum(x * x for x in a),
        sum(x * x for x in b),
        sum(x * x for x in c),
        sum(x * y for x, y in zip(a, b)),
        sum(x * y for x, y in zip(a, c)),
    )


def parse(path):
    sr = read(
        path / "yosh.pdf",
        "6a04981cc702eb237e3a79cc510d7334ceddd4ddd87a9ddb8dd99ee61bf7acbc",
    )
    raw = read(
        path / "jom.pdf",
        "d68a3116e2a293c6505c98c17b2d69e45e7b234caf54a31987a23dcea5877929",
    )

    def carbon(x):
        if x == "–":
            return None
        # The embedded font renders the minus as a leading 2 on extraction.
        assert re.fullmatch(r"2[0-9]{1,2}\.\d", x)
        return -int(x[1:].replace(".", ""))

    tab = {
        raw[i + 1]: raw[i + 2 : i + 9]
        for i, r in enumerate(raw)
        if r == "Yoshigo" and raw[i + 1].isdigit()
    }
    srrows = re.findall(
        r"\b(\d{3}) (male|female) (young adult|middle adult|old adult|adult|adolescent) .{1,40}?0\.(\d{6}) +(?:0\.\d{6}|–) +(local|immigrant)",
        " ".join(" ".join(sr).split()),
    )
    assert len(srrows) == len(set(r[0] for r in srrows)) == 39
    rows = []
    for key, sex, age, s, tag in srrows:
        if key not in tab:
            continue
        a = tab[key]
        assert sex == a[0].lower() and age == a[1].lower()
        assert (int(s) > 709200) == (tag == "immigrant")
        rows.append(
            (
                int(s),
                carbon(a[3]),
                carbon(a[4]),
                int(a[5].replace(".", "")) if a[5] != "–" else None,
                age,
                sex,
            )
        )
    assert len(rows) == len(tab) == 38
    assert (
        moments(rows) == TOTAL and moments([r for r in rows if r[0] > 709200]) == HIGH
    )
    return rows


def residual(rows, t, j):
    mu = {g: mean(r[j] for r in rows if (r[0] > t) == g) for g in (False, True)}
    return [r[j] - mu[r[0] > t] for r in rows]


def audit(rows):
    paired = [r for r in rows if r[2] is not None]
    for label, subset in [
        ("adult", [r for r in paired if r[4] != "adolescent"]),
        ("middle", [r for r in paired if r[4] == "middle adult"]),
    ]:
        print(
            label,
            len(subset),
            *(
                round(
                    correlation(
                        residual(subset, 709200, 1), residual(subset, 709200, j)
                    ),
                    3,
                )
                for j in (2, 3)
            ),
        )

    def adjust(j):
        return [
            r[j]
            - mean(
                z[j] for z in paired if (z[0] > 709200, z[5]) == (r[0] > 709200, r[5])
            )
            for r in paired
        ]

    print(
        "sex by strontium",
        *(round(correlation(adjust(1), adjust(j)), 3) for j in (2, 3)),
    )
    for t in (709100, 709200, 709300, 709400, 709500):
        print(
            t,
            *(
                round(correlation(residual(paired, t, 1), residual(paired, t, j)), 3)
                for j in (2, 3)
            ),
        )
    for j in (2, 3):
        corrs = []
        for i in range(len(paired)):
            p = paired[:i] + paired[i + 1 :]
            corrs.append(correlation(residual(p, 709200, 1), residual(p, 709200, j)))
        print(j, round(min(corrs), 3), round(max(corrs), 3))


if __name__ == "__main__":
    audit(parse(Path(sys.argv[1])))
