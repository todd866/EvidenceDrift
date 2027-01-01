"""NHL-005, Ji and Zhao, Mendeley Data doi:10.17632/3789kn3wds.2 (CC BY 4.0).
Pass the adverse-event workbook, then the clinical workbook. Aggregate output only.
"""

from collections import Counter
from hashlib import sha256
from pathlib import Path
from sys import argv
from zipfile import ZipFile
import xml.etree.ElementTree as ET


def load(path, digest, arm, columns):
    path = Path(path)
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("Unexpected workbook version")
    with ZipFile(path) as z:
        strings = [
            "".join(x.itertext()) for x in ET.fromstring(z.read("xl/sharedStrings.xml"))
        ]
        sheet = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    rows = []
    for row in sheet.findall(".//{*}row"):
        record = {}
        for cell in row.findall("{*}c"):
            col = cell.get("r").rstrip("0123456789")
            if col not in "A" + arm + columns or len(col) != 1:
                continue
            v = cell.findtext("{*}v")
            if v is not None:
                record[col] = strings[int(v)] if cell.get("t") == "s" else v
        if record:
            rows.append(record)
    _, header, *body = rows
    assert header["A"] == "Patient ID" and header[arm] == "Treatment group"
    indexed = {r["A"]: (r[arm], tuple(r[k] for k in columns)) for r in body}
    assert len(indexed) == len(body) == 474
    return indexed, [header[k] for k in columns]


def evaluate(data, grade, omit, allowed, max_terms):
    count = Counter()
    for response, values in data:
        passes = (
            sum(x >= grade for j, x in enumerate(values) if j not in omit) <= max_terms
        )
        count["qualify"] += passes
        count["response"] += response in allowed
        count["both"] += passes and response in allowed
        count["unknown"] += passes and response == "/"
    a, b = count["qualify"], count["response"]
    return a, b, max(0, a + b - len(data)), min(a, b), count["both"], count["unknown"]


def main(ae_path, clinical_path):
    ae, names = load(
        ae_path,
        "87816863816d7542020dd02affcb88dbf958830063cc185c09fb25c5f45bdf46",
        "B",
        "CDEFGHIJKLMNOPQRST",
    )
    clinical, cols = load(
        clinical_path,
        "b7275db2817eec805307c0df70446883c0109be3aa535c94ffe0aa8df9123624",
        "D",
        "O",
    )
    assert cols == ["Response evaluation"] and ae.keys() == clinical.keys()
    assert names[:3] == ["Anaemia", "Neutropenia", "Thrombocytopenia"]
    groups = {"R-CEOP90": [], "R-DA-EDOCH": []}
    for key, (arm, values) in ae.items():
        other, (response,) = clinical[key]
        assert arm == other and response in {"CR", "PR", "SD", "PD", "/"}
        assert len(values) == 18 and set(values) <= set("01234")
        groups[arm].append((response, tuple(map(int, values))))
    for arm, data in groups.items():
        assert len(data) == 237
        print(arm, Counter(r for r, _ in data))
        for grade in range(1, 5):
            loads = [sum(x >= grade for x in values) for _, values in data]
            print(
                "grade >=",
                grade,
                "total terms",
                sum(loads),
                "at least k:",
                [sum(x >= k for x in loads) for k in range(1, 19)],
            )
        for allowed in ({"CR"}, {"CR", "PR"}):
            for omit in ((), (1,), (0, 1, 2)):
                for limit in (0, 1):
                    print(
                        sorted(allowed),
                        omit,
                        limit,
                        "pass, respond, lower, upper, linked, missing among pass",
                        evaluate(data, 3, omit, allowed, limit),
                    )
    for k in range(3):
        paired = [evaluate(data, 3, (), {"CR"}, k) for data in groups.values()]
        left, right = paired
        print(
            "CR, maximum terms",
            k,
            "difference range and observed in people",
            left[2] - right[3],
            left[3] - right[2],
            left[4] - right[4],
        )
    for omit in range(18):
        print(
            "drop",
            names[omit],
            "CR without grade >=3",
            [evaluate(d, 3, (omit,), {"CR"}, 0)[4] for d in groups.values()],
        )


if __name__ == "__main__":
    main(*argv[1:])
