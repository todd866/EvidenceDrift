"""Audit expected DNA length per detected tract, in base pairs."""
import ast
import hashlib
import math
from pathlib import Path
import random
import sys
from types import SimpleNamespace
import xml.etree.ElementTree as ET

C = 50000
L = 33287


def source(folder, name, digest):
    data = (Path(folder) / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(name)
    return data


def published(folder):
    script = source(folder, "estimator", "c554bda8060c22c65a6a6d92828ae7cf5027b11a3d09596ed35af6f2764f68ca")
    # Only the two reviewed arithmetic functions from this exact revision.
    funcs = []
    for node in ast.parse(script).body:
        if isinstance(node, ast.FunctionDef) and node.name == "calculate_missingAMHIRs":
            env = {"np": SimpleNamespace(exp=math.exp), "truncation_point": C, "__builtins__": {}}
            exec(compile(ast.Module([node], []), "estimator", "exec"), env)
            funcs.append(env[node.name])
    if len(funcs) != 2:
        raise ValueError("function count")
    return funcs


def totals(scale, cutoff=C):
    """Expected detected, script-adjusted and model-total bp per detection."""
    q = math.exp(-cutoff / scale)
    seen = scale + cutoff
    full = scale / q
    return seen, seen + (1-q)*(full-seen), full


def mixture(a, b, target=L):
    """Weights among detections. Tail probability is conditional on detection."""
    if not 0 < a < target < b:
        raise ValueError("scales must bracket target")
    w = (b-target)/(b-a)
    full = w*totals(a)[2] + (1-w)*totals(b)[2]
    tail = w*math.exp(-C/a) + (1-w)*math.exp(-C/b)
    return w, full, tail


def simulate(scale, draws=500000):
    rng = random.Random(971)
    n = seen = mass = 0
    for _ in range(draws):
        length = rng.expovariate(1/scale)
        mass += length
        if length >= C:
            n += 1
            seen += length
    return n, seen/n, mass/n


def main(folder):
    xml = source(folder, "article", "59ecfb39f19fb435e222e6243e98352248bb132e675a1be11676f599ca72482c")
    rows = [[''.join(c.itertext()) for c in r]
            for r in ET.fromstring(xml).find('.//table-wrap').findall('.//tbody/tr')]
    funcs = published(folder)
    print("XML Table 1 rows", len(rows))
    for label, col in [('AMHIR', 2), ('NIR', 1)]:
        scales = [float(r[col])*1000 for r in rows if r[col] != 'N/A']
        deficits = []
        for s in scales + [L]:
            seen, script, full = totals(s)
            for fn in funcs:
                for n in (1, 237):
                    if not math.isclose(seen + fn(1/s, n)[3]/n, script, rel_tol=1e-12):
                        raise ValueError((s, n))
            deficits.append(100*(1-script/full))
        deficits.pop()  # extra exact example
        print(f"{label} n={len(scales)} bp={min(scales):.0f}..{max(scales):.0f} deficit %={min(deficits):.4f}..{max(deficits):.4f}")
    for missing in (True, False):
        mb = [float(r[4].split()[0]) for r in rows if (r[1]=='N/A') == missing]
        print(f"NIR scale absent={missing} published Mb={min(mb):.2f}..{max(mb):.2f}")
    seen, script, full = totals(L)
    print(f"bp per detection seen={seen} script={script:.2f} model={full:.2f} deficit={100*(1-script/full):.4f}%")
    n, obs, truth = simulate(L)
    print(f"simulated n={n} seen={obs:.2f} script={obs+script-seen:.2f} adjusted={obs+full-seen:.2f} truth={truth:.2f}")
    print(f"single P(>=100 kb | >=50 kb)={math.exp(-C/L):.5f}")
    for a,b in [(25000,45000),(15000,60000),(10000,60000)]:
        w,total,tail = mixture(a,b)
        print(f"{a}+{b} short detected share={w:.5f} total={total:.2f} ratio={total/full:.4f} tail={tail:.5f}")


if __name__ == "__main__":
    main(sys.argv[1])
