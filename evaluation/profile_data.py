"""In-memory trial extracts. Only aggregate tables leave these functions."""

import csv
import hashlib
import io
import subprocess
from urllib.request import urlopen

DIGEST = {
    "colon": "6f3472a64f696e3195daa198f054180c3e4c66408f7fb8c548c6f4c7b8f898ee",
    "pbc": "797ea9b6abfec34297ef07f361a2e0bfdd90c3c2def180adf8547ea30e75b613",
    "veteran": "3fba5cb9b15a10ab94d54e28b54d2c39d95c27b0fcff1c57aee0eb7edfd93950",
    "cgd0": "38f417842f7dad3fcce91407df2084d577b18da3531260d9524fe3e42c2f923f",
    "udca": "2b0df4521042311276cec9334bc6dce7d7a7495df113a5d3131c882849922bb3",
    "gbsg": "9fa0fef0575d04d3273869be28405307f1b02993751498e8a0c844541cccd5d9",
    "retinopathy": "b3152f26c7b0c52a990c0e97aa5d47b2a288c7ad6d7d06a8126567d3055ec656",
}
IST = "e32ecb5aeedd18a41584e855e1d25fff358577880856ad9fd15048ef89978116"


def fetch(url, expected):
    with urlopen(url, timeout=45) as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("edition changed")
    return raw


def table():
    return [[[0, 0] for _ in range(8)] for _ in range(2)]


def add(t, arm, a, b, c, event):
    j = 4 * int(a) + 2 * int(b) + int(c)
    t[int(arm)][j][0] += 1
    t[int(arm)][j][1] += int(event)


def present(s):
    return s.strip() not in {"", "NA", "NaN"}


def extract(name):
    raw = fetch(
        "https://vincentarelbundock.github.io/Rdatasets/csv/survival/" + name + ".csv",
        DIGEST[name],
    )
    t = table()
    seen = set()

    def num(key):
        return float(row[key])

    for row in csv.DictReader(io.StringIO(raw.decode())):
        if name == "colon" and (row["etype"] != "2" or row["rx"] == "Lev"):
            continue
        if name == "pbc" and not present(row["trt"]):
            continue
        if name == "udca" and not present(row["riskscore"]):
            continue
        uid = row.get("id", row.get("pid", row["rownames"]))
        key = (uid, row["trt"] if name == "retinopathy" else "")
        if key in seen:
            raise ValueError("unexpected repeat")
        seen.add(key)
        if name == "colon":
            add(
                t,
                row["rx"] == "Lev+5FU",
                num("age") >= 65,
                num("sex") == 1,
                num("obstruct") == 1,
                num("status"),
            )
        elif name == "pbc":
            add(
                t,
                num("trt") == 1,
                num("age") >= 50,
                num("bili") >= 2,
                num("hepato") == 1,
                num("status") == 2,
            )
        elif name == "veteran":
            add(
                t,
                num("trt") == 2,
                num("age") >= 60,
                num("karno") >= 60,
                num("prior") == 10,
                num("status"),
            )
        elif name == "cgd0":
            add(
                t,
                num("treat"),
                num("age") >= 12,
                num("inherit") == 1,
                num("propylac") == 1,
                present(row["etime1"]),
            )
        elif name == "udca":
            add(
                t,
                num("trt"),
                num("stage") == 1,
                num("bili") >= 2,
                num("riskscore") >= 5,
                present(row["death.dt"]) or present(row["tx.dt"]),
            )
        elif name == "gbsg":
            add(
                t,
                num("hormon"),
                num("meno") == 1,
                num("nodes") >= 4,
                num("size") >= 30,
                num("status"),
            )
        elif name == "retinopathy":
            add(
                t,
                num("trt"),
                row["type"] == "juvenile",
                num("risk") >= 10,
                num("age") >= 30,
                num("status"),
            )
    if name == "retinopathy" and len({u for u, _ in seen}) * 2 != len(seen):
        raise ValueError("missing paired eye")
    return t


SCRIPT = """
e=new.env()
f=file("stdin","rb"); b=readBin(f,"raw",n=10000000); close(f)
r=rawConnection(memDecompress(b,"unknown")); load(r,envir=e); close(r)
d=e$IST
stopifnot(nrow(d)==19435, all(d$RXASP %in% c('N','Y')))
profile=4*(d$AGE>=75)+2*(d$SEX=='F')+(d$RCONSC!='F')
if (Sys.getenv("PROFILE_DEPTH")=="5") profile=4*profile+2*(d$RSBP>=160)+(d$RDELAY>=12)
stopifnot(!anyNA(profile),!anyNA(d$ID14),all(d$ID14 %in% 0:1))
for (y in list(d$ID14==1,ifelse(d$OCCODE %in% 1:4,d$OCCODE %in% 1:2,NA))){
 for (arm in c("N","Y")) for(j in 0:(2^as.integer(Sys.getenv("PROFILE_DEPTH"))-1)){
  m=y[d$RXASP==arm & profile==j & !is.na(y)]
  cat(length(m),sum(m),"\\n")
 }
}
"""


def stroke(depth=3):
    import os

    if depth not in (3, 5):
        raise ValueError("depth")
    size = 2**depth
    raw = fetch("https://raw.githubusercontent.com/hehta/RESIDE/main/data/IST.rda", IST)
    b = subprocess.check_output(
        ["Rscript", "--vanilla", "-e", SCRIPT],
        input=raw,
        env={**os.environ, "PROFILE_DEPTH": str(depth)},
    )
    rows = [list(map(int, x.split())) for x in b.decode().splitlines()]
    if len(rows) != size * 4:
        raise ValueError("malformed stroke extract")
    return [[rows[i : i + size], rows[i + size : i + size * 2]] for i in [0, size * 2]]


def panel():
    for name in DIGEST:
        yield name, extract(name)
    first, late = stroke()
    yield "IST", first
    yield "IST6", late
