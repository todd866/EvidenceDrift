"""Cross-check demographic recipes and simulate marginal genealogies."""

import ast
import math
from hashlib import sha256
from pathlib import Path
import sys
import zipfile
import msprime
import numpy as np
import openpyxl


def sources(root, model):
    with (
        zipfile.ZipFile(root / "tag66.zip") as tag,
        zipfile.ZipFile(root / "hub66.zip") as journal,
    ):
        assert (
            sha256((root / "hub66.zip").read_bytes()).hexdigest()
            == "70f06cc160ee5a30e03ab212ff3c2f26579ddf1e0c7228ec551b888f7b4e55ac"
        )
        assert tag.comment == b"98e25c0065328907dbbd1ed0d4bcaeca3ac3e597"
        a = journal.read(f"Supplementary Code/Supplementary Code {model}.py")
        b = tag.read(f"ValliniHub2024-1.0.0/SupplementaryCode{model}.py")
        assert ast.dump(ast.parse(a)) == ast.dump(ast.parse(b))
    return ast.parse(a).body


# Read only numeric definitions and demography declarations. No execution of downloaded scripts.
def setup(root, model, N=41000):
    env = {"N": N}
    dem = msprime.Demography()

    def val(x):
        if isinstance(x, ast.Constant):
            return x.value
        if isinstance(x, ast.Name):
            return env[x.id]
        if isinstance(x, ast.List):
            return list(map(val, x.elts))
        if isinstance(x, ast.UnaryOp) and isinstance(x.op, ast.USub):
            return -val(x.operand)
        if isinstance(x, ast.BinOp):
            a, b = val(x.left), val(x.right)
            return {
                ast.Add: lambda: a + b,
                ast.Sub: lambda: a - b,
                ast.Mult: lambda: a * b,
                ast.Div: lambda: a / b,
            }[type(x.op)]()
        if isinstance(x, ast.Call):
            return {"int": int, "math.exp": math.exp}[ast.unparse(x.func)](
                val(x.args[0])
            )
        raise ValueError(ast.dump(x))

    for node in sources(root, model):
        if isinstance(node, ast.Assign):
            if node.targets[0].id == "demography":
                continue
            for target in node.targets:
                env[target.id] = val(node.value)
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            call = node.value
            method = call.func.attr
            assert call.func.value.id == "demography" and method in (
                "add_population",
                "add_admixture",
                "add_population_split",
                "add_mass_migration",
                "sort_events",
            )
            getattr(dem, method)(
                *map(val, call.args), **{kw.arg: val(kw.value) for kw in call.keywords}
            )
            if method == "sort_events":
                return dem, env
    raise ValueError("missing completion")


def recipe(d, name):
    if name in ("WEA", "WEA2", "BEA", "EEA"):
        return np.array([name in ("WEA", "WEA2"), name == "BEA", name == "EEA"], float)
    (event,) = [e for e in d.events if getattr(e, "derived", None) == name]
    return sum(p * recipe(d, s) for p, s in zip(event.proportions, event.ancestral))


def hazard(d, lo, hi):
    pop = d["BEA"]
    r = pop.growth_rate
    size = lambda t: pop.initial_size * math.exp(-r * t)
    h = (1 / size(hi) - 1 / size(lo)) / (2 * r)
    return size(lo), size(hi), -math.expm1(-h)


def local(d, v, shares):
    # New targets use separate intermediate populations with the archived growth curve.
    for w in ("WEA", "WEA2"):
        for i, (a, b, c) in enumerate(shares):
            name = w + str(i) + "mix"
            ref = d[w + "_BEA_EEA_a"]
            for p in (name, name + "mid"):
                d.add_population(
                    name=p, initial_size=ref.initial_size, growth_rate=ref.growth_rate
                )
            d.add_admixture(
                time=v["t_ADM2"],
                derived=name,
                ancestral=[name + "mid", "EEA"],
                proportions=[a + b, c],
            )
            d.add_admixture(
                time=v["t_BEA2WEA"],
                derived=name + "mid",
                ancestral=[w, "BEA"],
                proportions=[a / (a + b), b / (a + b)],
            )
            np.testing.assert_allclose(recipe(d, name), [a, b, c], atol=1e-12)
    d.sort_events()


def simulate(d, v, shares, seed, n):
    local(d, v, shares)
    pops = [w + str(i) + "mix" for w in ("WEA", "WEA2") for i in range(4)]
    samples = [
        msprime.SampleSet(1, population=p, ploidy=1)
        for p in pops + ["KOS", "BEA", "BEA"]
    ]
    counts = np.zeros((n, 9), dtype=int)
    for i, ts in enumerate(
        msprime.sim_ancestry(
            samples=samples,
            demography=d,
            sequence_length=1,
            num_replicates=n,
            random_seed=seed,
        )
    ):
        tree = ts.first()
        counts[i, :8] = [tree.tmrca(k, 8) < v["t_WEA_EEA_split"] for k in range(8)]
        counts[i, 8] = tree.tmrca(9, 10) < v["t_BEA_split"]
    return counts


def inputs(root):
    b = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)
    assert (
        sha256((root / "hub.xlsx").read_bytes()).hexdigest()
        == "642f9ae591d7cd6b2fd94bc05842ad0463b98bd2401c39043cbda153eb96c3c1"
    )
    tab = {
        r[0]: np.array(r[1:]) / 100 for r in list(b["Supplementary Data 9"].values)[3:]
    }
    targets = {
        r[0]: [r[4], r[1], r[3]] for r in list(b["Supplementary Data 11"].values)[3:]
    }
    b.close()
    return tab, np.array(
        [
            targets[g]
            for g in [
                "DashtiKozy_BA",
                "Dzharkutan_BA",
                "Kashkarchi_BA",
                "SappaliTepe_BA",
            ]
        ]
    )


def kos(d, v):
    # WEA alone is in the KOS population during the earlier backwards interval.
    a, b, c = (v[i] for i in ("t_KOS_split", "t_WEA_split", "t_WEA_EEA_split"))
    pop = d["WEA"]
    r = pop.growth_rate
    extra = (math.exp(r * b) - math.exp(r * a)) / (2 * r * pop.initial_size)
    common = (c - b) / (2 * d["HUB_WEA"].initial_size)
    return -np.expm1(-np.array([extra + common, common]))


def main(root, n=8192):
    tab, shares = inputs(root)
    for model, change in [(1, False), (2, False), (2, True)]:
        d, v = setup(root, model)
        if change:
            d["BEA"].growth_rate = v["r_BEA"]
        print("model", model, "use size-setting rate", change)
        if not change:
            for label, expected in tab.items():
                actual = recipe(d, label)
                np.testing.assert_allclose(
                    actual, recipe(d, label.replace("WEA", "WEA2"))
                )
                if not np.allclose(expected, actual):
                    print(label, "table", expected, "code", actual)
        lo = v["t_BEA2WEA"] + 1
        hi = v["t_BEA_split"]
        print(
            "BEA generations, size rate, actual rate, entry size, split size, coalescence",
            lo,
            hi,
            v["r_BEA"],
            d["BEA"].growth_rate,
            *np.round(hazard(d, lo, hi), 6),
        )
        print(
            "KOS early analytic probabilities per unit western ancestry",
            kos(d, v).round(7),
        )
        if change:
            original, _ = setup(root, model)
            start = v["t_BEA2WEA"]
            diff = hazard(original, start, hi)[2] - hazard(d, start, hi)[2]
            print(
                "change in pair probability for two independent paths, min/max",
                np.round(
                    [shares[:, 1].min() ** 2 * diff, shares[:, 1].max() ** 2 * diff], 7
                ),
            )
        y = simulate(d, v, shares, 66000 + 10 * model + int(change), n)
        print(
            "replicates",
            n,
            "BEA pair count",
            y[:, 8].sum(),
            "KOS early counts by source",
            y[:, :8].sum(0),
        )
        print(
            "KOS marginal per unit western ancestry",
            np.round(y[:, :8].mean(0).reshape(2, 4) / shares[:, 0], 5),
        )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
