"""Replay a LeanScience batch. Only integer templates become Lean code."""

import gzip
import json
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from .citation_claim import generate
from .lean_science import NOTICE, TABLE, decode, positive

ROOT = Path(__file__).resolve().parents[1]


def expansion(data):
    edges, flags = decode(data)
    for s in edges:
        yield f"{s}\n"
    for s, targets in edges.items():
        for t in targets:
            yield f"{s} {t} {flags.get((s, t), 0)}\n"


def table_notices(data, evidence):
    """The observation is a notice link in this edition, never author knowledge."""
    if sha256(data).hexdigest() != evidence["graph"]:
        raise ValueError("different graph")
    _, flags = decode(data)
    out = []
    for (s, t), m in flags.items():
        if m & (TABLE | NOTICE) != TABLE | NOTICE:
            continue
        rid, notices, locations = evidence["receipts"][f"{s}/{t}"]
        if not rid or not notices or not any(hit[1] == "tr" for hit in locations):
            raise ValueError("missing table or notice receipt")
        for notice in notices:
            if (
                not notice.startswith("PMC")
                or not notice[3:].isascii()
                or not notice[3:].isdecimal()
                or not positive(int(notice[3:]))
            ):
                raise ValueError("bad notice")
            out.append((s, t, int(notice[3:])))
    return sorted(set(out))


def repeated(rows):
    """Emit one check per pair of distinct citing PMIDs sharing a notice."""
    seen = {}
    for s, t, n in rows:
        if not all(map(positive, (s, t, n))):
            raise ValueError("invalid identifier")
        key = s, n
        if key in seen and seen[key] != t:
            u = seen[key]
            yield (
                f"theorem repeated_{s}_{n}_{u}_{t} :\n"
                f"    let x : Nat × Nat × Nat := ({s},{u},{n})\n"
                f"    let y : Nat × Nat × Nat := ({s},{t},{n})\n"
                "    x.1 = y.1 ∧ x.2.2 = y.2.2 ∧ x.2.1 ≠ y.2.1 := by decide\n"
            )
        else:
            seen[key] = t


def verify(folder, source=None):
    folder = folder.resolve()
    graph = folder / "science.lsc"
    data = graph.read_bytes()
    evidence = json.loads(gzip.decompress((folder / "receipts.json.gz").read_bytes()))
    rows = table_notices(data, evidence)
    with TemporaryDirectory() as tmp:
        path = Path(tmp)
        dump = path / "records"
        with dump.open("w") as f:
            subprocess.run(
                ["lean", "--run", "lean/LeanScience.lean", graph, "--dump"],
                cwd=ROOT,
                stdout=f,
                check=True,
            )
        with dump.open() as f:
            for i, line in enumerate(expansion(data), 1):
                if line != f.readline():
                    raise ValueError(f"Lean disagrees at line {i}")
            if f.readline():
                raise ValueError("excess Lean records")
        proofs = list(repeated(rows))
        if source is not None:
            proofs.append(generate(folder, source.read_bytes()))
        if proofs:
            module = path / "Citations.lean"
            module.write_text("\n".join(proofs))
            subprocess.run(["lean", module], cwd=ROOT, check=True)
        return {
            "table_notice_triples": rows,
            "certificates": len(proofs),
            "lean_bytes": sum(len(p.encode()) for p in proofs),
        }


if __name__ == "__main__":
    print(json.dumps(verify(*map(Path, sys.argv[1:]))))
