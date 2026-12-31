"""Lineage contrasts conditional on published demographic fits."""

import sys
from hashlib import sha256
from itertools import product
from pathlib import Path
from subprocess import check_output

import demes
import msprime
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog

REV = "1abc7eebce673f26d9dd80c3a0c34399677fedf4"
AGES = (
    np.array(
        [
            50,
            80,
            85,
            90,
            95,
            100,
            105,
            110,
            115,
            119,
            120,
            125,
            130,
            135,
            150,
            200,
            300,
            500,
        ]
    )
    * 1000
)


def graphs(root):
    for line in Path(__file__).with_name("stem-inputs.tsv").read_text().splitlines():
        p, h = line.split()
        url = f"https://raw.githubusercontent.com/apragsdale/african-structure-paper/{REV}/demes_models/{p}"
        b = (
            (root / p).read_bytes()
            if root
            else check_output(
                ["curl", "-fsSL", "--retry", "2", "--max-time", "60", url]
            )
        )
        assert sha256(b).hexdigest() == h
        g = demes.loads(b.decode())
        assert g.time_units == "years" and g.generation_time == 29
        yield p[:-5], g


def propagate(g, start=0, ages=AGES, samples=("Nama", "Gumuz")):
    # Backwards from a single present lineage. Use all breakpoints.
    ids = {d.name: i for i, d in enumerate(g.demes)}
    n = len(ids)
    state = np.eye(n)[[ids[s] for s in samples]]
    times = {*ages, *(p.time for p in g.pulses), *(d.start_time for d in g.demes)}
    for m in g.migrations:
        times.update([m.start_time, m.end_time])
    prev = start
    out = []
    for t in sorted(x for x in times if start <= x <= max(ages)):
        q = np.zeros((n, n))
        for m in g.migrations:
            if m.end_time < (prev + t) / 2 < m.start_time:
                q[ids[m.dest], ids[m.source]] += m.rate
        q -= np.diag(q.sum(axis=1))
        state = state @ expm(q * ((t - prev) / 29))
        if t in ages and t > start:
            out.append(state.copy())
        for p in reversed(g.pulses):
            if p.time == t:
                moved = state[:, ids[p.dest]].copy()
                state[:, ids[p.dest]] *= 1 - sum(p.proportions)
                for src, w in zip(p.sources, p.proportions, strict=True):
                    state[:, ids[src]] += w * moved
        for d in reversed(g.demes):
            if d.start_time == t:
                for a, w in zip(d.ancestors, d.proportions, strict=True):
                    state[:, ids[a]] += w * state[:, ids[d.name]]
                state[:, ids[d.name]] = 0
        prev = t
    return np.array(out)


def balanced(a, b):
    # Maximise min(a.h, 1-b.h). Fractional knapsack budget (a+b).h = 1.
    left = 1.0
    h = np.zeros_like(a)
    for i in sorted(np.where(a + b > 0)[0], key=lambda i: -a[i] / (a[i] + b[i])):
        h[i] = min(1.0, left / (a[i] + b[i]))
        left = max(0.0, left - h[i] * (a[i] + b[i]))
    assert abs(a @ h + b @ h - 1) < 1e-10
    c = np.r_[np.zeros(len(a)), -1.0]
    result = linprog(
        c, A_ub=[np.r_[-a, 1.0], np.r_[b, 1.0]], b_ub=[0, 1], bounds=(0, 1)
    )
    assert result.success and abs(result.fun + a @ h) < 1e-7
    return a @ h


def run(root):
    families = {"continuous": [], "merger": []}
    samples = []
    print("years", *AGES)
    for path, g in graphs(root):
        dem = msprime.Demography.from_demes(g)
        names = [d.name for d in g.demes]
        loc = dem.debug().lineage_probabilities(np.r_[0, AGES / 29])[
            1:, [dem[x].id for x in ("Nama", "Gumuz")], :
        ][:, :, [dem[x].id for x in names]]
        if "relaxed_divergences" in path:
            earlier = loc.copy()
            events = dem.events
            split = next(
                i
                for i, e in enumerate(events)
                if type(e).__name__ == "PopulationSplit" and e.derived == ["GBR"]
            )
            pulse = next(
                i
                for i, e in enumerate(events)
                if type(e).__name__ == "MassMigration"
                and e.source == "GBR"
                and e.dest == "NI"
            )
            assert pulse == split + 1 and events[pulse].time == events[split].time
            events[split], events[pulse] = events[pulse], events[split]
            loc = dem.debug().lineage_probabilities(np.r_[0, AGES / 29])[
                1:, [dem[x].id for x in ("Nama", "Gumuz")], :
            ][:, :, [dem[x].id for x in names]]
            i = list(AGES).index(100000)
            print("split then pulse / pulse then split at 100ka: Vindija %, balanced %")
            for arr in (earlier, loc):
                print(
                    *(
                        f"{v * 100:.5f}"
                        for v in [*arr[i, :, names.index("Vindija")], balanced(*arr[i])]
                    )
                )
        manual = propagate(g)
        np.testing.assert_allclose(manual, loc, atol=1e-6, rtol=0)
        loc = manual
        np.testing.assert_allclose(loc.sum(axis=2), 1, atol=1e-9, rtol=0)
        tv = abs(loc[:, 0] - loc[:, 1]).sum(axis=1) / 2
        scores = np.array([balanced(a, b) for a, b in loc])
        assert np.all(scores <= (1 + tv) / 2 + 1e-9)
        assert np.all(np.diff(tv) < 1e-9) and np.all(np.diff(scores) < 1e-9)
        print(path)
        for label, v in (("gap", tv), ("balanced", scores)):
            print(label, *(f"{100 * z:.3f}" for z in v))
        f = path.split("/")[-1]
        if "without" in f or "single_origin" in f:
            continue
        key = "continuous" if f.startswith("continuous") else "merger"
        families[key].append([tv, scores])
        future = []
        for start in [0, 5000, 20000, 40000, 60000, 80000]:
            assert min(g[x].start_time for x in ("Nama", "Gumuz")) > start
            via = dem.debug().lineage_probabilities(
                [start / 29, 100000 / 29], sample_time=start / 29
            )[-1, [dem[x].id for x in ("Nama", "Gumuz")], :][
                :, [dem[x].id for x in names]
            ]
            alt = propagate(g, start)[list(AGES[AGES > start]).index(100000)]
            np.testing.assert_allclose(via, alt, atol=1e-6, rtol=0)
            future.append(balanced(*alt) * 100)
        print("sample age 0 5 20 40 60 80 ka to 100ka", *(f"{v:.3f}" for v in future))
        samples.append(future)
        a, b = loc[list(AGES).index(100000)]
        active = (a + b) > 1e-10
        hard = max(
            min(a[active] @ h, 1 - b[active] @ h)
            for h in product((0.0, 1.0), repeat=int(sum(active)))
        )
        assert hard <= future[0] / 100 + 1e-9
        raw = g.asdict()
        raw["pulses"] = [p for p in raw["pulses"] if p["time"] >= 5000]
        alternative = propagate(demes.Graph.fromdict(raw))[list(AGES).index(100000)]
        print(
            "hard, drop pulses <5ka",
            f"{100 * hard:.3f} {100 * balanced(*alternative):.3f}",
        )
        if path.startswith("model_fits/"):
            for t, ab in zip(AGES, loc):
                if t in (100000, 120000, 150000):
                    print(
                        t,
                        *[
                            f"{name} {100 * a:.3f}/{100 * b:.3f}"
                            for name, (a, b) in zip(names, ab.T)
                            if a + b > 1e-7
                        ],
                    )
    print("age sensitivity min max count>=80")
    for v in np.array(samples).T:
        print(f"{min(v):.3f} {max(v):.3f}", int(sum(v >= 80)))
    for key, vals in families.items():
        print(key, len(vals))
        for t in (80000, 95000, 100000, 115000, 120000, 125000, 135000, 150000):
            v = np.array(vals)[:, :, list(AGES).index(t)] * 100
            print(
                t,
                *(f"{z:.3f}" for z in [*v.min(axis=0), *v.max(axis=0)]),
                int(sum(v[:, 1] >= 80)),
            )


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
